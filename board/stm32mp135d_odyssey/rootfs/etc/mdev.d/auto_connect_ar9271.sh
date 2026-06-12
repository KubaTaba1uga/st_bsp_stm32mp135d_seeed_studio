#!/bin/sh

set -xeu

SYSFS_PATH=$(usb_dev_2_sysfs.py "/dev/$MDEV")
VENDOR_ID=$(cat "$SYSFS_PATH/idVendor")
PRODUCT_ID=$(cat "$SYSFS_PATH/idProduct")

if [ $VENDOR_ID = "0cf3" ] && [ $PRODUCT_ID = "9271" ]; then
    case "$ACTION" in
	add)
            ifup wlan0
	    ;;
	remove)
            ifdown wlan0
	    ;;
    esac    

fi
