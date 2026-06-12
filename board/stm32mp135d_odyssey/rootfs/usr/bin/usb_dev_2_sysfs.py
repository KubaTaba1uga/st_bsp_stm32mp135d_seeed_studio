#!/usr/bin/python
import argparse
import pathlib
import glob


def main():
    args = parse_args()
    path = None

    if not (args.usb_dev.startswith("dev/bus/usb") or args.usb_dev.startswith("/dev/bus/usb")):
        raise ValueError(f"{args.usb_dev} needs to reisde in '/dev/bus/usb/'!")
    
    usb_dev_path = pathlib.Path(args.usb_dev)
    if not usb_dev_path.exists():
        raise ValueError(f"{usb_dev_path} does not exists!")
    
    path_chunks= str(usb_dev_path).replace("dev/bus/usb", "").replace("//", "/").split("/")
    path_chunks= [chunk for chunk in path_chunks if chunk]

    if len(path_chunks) != 2:
        raise ValueError(f"{usb_dev_path} does not have devnum and busnum!")
    
    bus_num, dev_num = path_chunks

    for path_str in glob.iglob("/sys/bus/usb/devices/**"):
        path = pathlib.Path(path_str)

        if not path.is_dir():
            continue

        path_busnum = path.joinpath("busnum")
        path_devnum = path.joinpath("devnum")

        if not (path_busnum.exists() and path_devnum.exists()):
            continue

        with open(path_busnum) as fp:
            path_busnum_val = fp.read()
            
        with open(path_devnum) as fp:
            path_devnum_val = fp.read()

        if not int(path_busnum_val) == int(bus_num):
            continue

        if not int(path_devnum_val) == int(dev_num):
            continue
        
        break

    print(path)    

def parse_args():
    parser = argparse.ArgumentParser(
                        prog='usb_dev_2_sysfs.py',
                        description='Convert usb dev path to sysfs path.',
                        epilog="Example: python usb_dev_2_sysfs.py /dev/bus/usb/003/001")

    parser.add_argument('usb_dev')

    return parser.parse_args()

if __name__ == "__main__":
    main()
