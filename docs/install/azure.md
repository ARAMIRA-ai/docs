---
title: Run ARAMIRA.ai on Microsoft Azure
description: Copy the ARAMIRA.ai VHD into Azure Storage, turn it into a managed disk and start an Azure VM from it.
---

# Run ARAMIRA.ai on Microsoft Azure

The ARAMIRA.ai image is a fixed-size VHD, the format Azure uses for its disks.
You copy it into a blob in your Azure Storage account, turn that blob into a
**managed disk**, and create a VM that boots from the disk. The copy runs
inside Azure, so nothing is downloaded to your computer.

This guide uses the Azure CLI (`az`). Run it from
[Azure Cloud Shell](https://shell.azure.com) or any computer with the Azure CLI
installed and signed in (`az login`).

<!-- TODO: code review (Dec 2026): Hyper-V drivers are in the image (dracut 90-azure.conf), no Azure agent, cloud-init removed. Still to confirm by a real boot on Azure (network interface naming). -->

## Choose your values

```bash
URL='<download link>'          # portal, Get started: right-click Download the VM, copy link
RG=aramira-rg                  # resource group (created below)
LOCATION=westeurope            # Azure region
STORAGE=aramira$RANDOM         # storage account name: 3-24 lower-case letters and digits, globally unique
VMNAME=aramira                 # the VM's name in Azure
VMSIZE=Standard_D4s_v5         # 4 vCPU, 16 GiB; Standard_D2s_v5 (2 vCPU, 8 GiB) is the minimum that fits
DNSLABEL=aramira-$RANDOM       # gives the VM the name $DNSLABEL.$LOCATION.cloudapp.azure.com
MYIP=<your public IP>          # the address you browse from, for the firewall rule
```

Pick a VM size with at least 2 vCPUs and 4 GiB of memory; 4 vCPUs and 8 GiB or
more are recommended. All current Azure VM sizes support AVX. See the
[requirements](index.md#requirements).

## Step 1 - Create a resource group and storage account

```bash
az group create --name $RG --location $LOCATION

az storage account create --resource-group $RG --name $STORAGE \
  --location $LOCATION --sku Standard_LRS --kind StorageV2

az storage container create --account-name $STORAGE --name vhd
```

Create the storage account in the same region as the VM.

## Step 2 - Copy the image into the storage account

Start a server-side copy of the image into a **page blob**. Azure requires a
page blob for disk images.

```bash
az storage blob copy start \
  --account-name $STORAGE \
  --destination-container vhd --destination-blob aramira.vhd \
  --destination-blob-type PageBlob \
  --source-uri "$URL"
```

The copy takes a while. Check its progress until the status is `success`:

```bash
az storage blob show --account-name $STORAGE --container-name vhd --name aramira.vhd \
  --query "properties.copy.{status:status, progress:progress}" -o table
```

## Step 3 - Create a managed disk from the blob

```bash
az disk create --resource-group $RG --name $VMNAME-osdisk \
  --location $LOCATION \
  --sku Premium_LRS \
  --os-type Linux \
  --hyper-v-generation V1 \
  --source "https://$STORAGE.blob.core.windows.net/vhd/aramira.vhd" \
  --source-storage-account-id "$(az storage account show -g $RG -n $STORAGE --query id -o tsv)"
```

- `--hyper-v-generation V1` is required: the image boots with legacy BIOS,
  which is what Azure calls generation 1.
- The disk gets the image's size, 62 GiB. Plan to add capacity soon after
  ARAMIRA.ai goes into use (see the [requirements](index.md#virtual-machine)).

## Step 4 - Create the VM

```bash
az vm create --resource-group $RG --name $VMNAME \
  --location $LOCATION \
  --size $VMSIZE \
  --attach-os-disk $VMNAME-osdisk --os-type linux \
  --public-ip-sku Standard \
  --public-ip-address-dns-name $DNSLABEL \
  --nsg-rule NONE

az vm boot-diagnostics enable --resource-group $RG --name $VMNAME
```

The VM boots from the disk as it is: ARAMIRA.ai keeps its own configuration and
does not use the usual Azure provisioning (no user name or SSH key is set).

Boot diagnostics let you see the VM's console in the Azure portal.

## Step 5 - Open the firewall

Allow HTTPS (443) and HTTP (80, needed for the setup wizard) to the VM. Until
setup is finished, allow them only from your own IP address, because the setup
wizard is not protected by a password:

```bash
az network nsg rule create --resource-group $RG --nsg-name ${VMNAME}NSG \
  --name allow-web --priority 1000 --direction Inbound --access Allow \
  --protocol Tcp --destination-port-ranges 80 443 \
  --source-address-prefixes $MYIP
```

After setup, widen the rule to the networks your users come from:

```bash
az network nsg rule update --resource-group $RG --nsg-name ${VMNAME}NSG \
  --name allow-web --source-address-prefixes <your users' networks>
```

The VM needs outbound internet access, which Azure allows by default. See
[Network requirements](../reference/network.md) if you restrict it.

## Step 6 - Find the address and set up ARAMIRA.ai

The first boot takes several minutes. You can watch it in the Azure portal: open
the VM, then **Help > Serial console** (or **Boot diagnostics**). When the VM is
up, the console shows its private `IPv4` address.

Users on the internet reach the VM by its public DNS name:

```bash
az vm show -d --resource-group $RG --name $VMNAME --query "{ip:publicIps, fqdn:fqdns}" -o table
```

Open `http://<fqdn>/` and continue with [Set up ARAMIRA.ai](../first-run/setup.md).
In the wizard, enter the DNS name (for example
`aramira-12345.westeurope.cloudapp.azure.com`) as the **Access URL**. If your
users reach Azure over a VPN or ExpressRoute instead, use the private address
or a DNS name of your own.

## Step 7 - Clean up the copy

When the VM runs, the blob is no longer needed. Delete it to stop paying for it:

```bash
az storage blob delete --account-name $STORAGE --container-name vhd --name aramira.vhd
```

## Everyday operations

```bash
az vm stop --resource-group $RG --name $VMNAME          # shut down (still billed for compute)
az vm deallocate --resource-group $RG --name $VMNAME    # shut down and stop compute billing
az vm start --resource-group $RG --name $VMNAME
```
