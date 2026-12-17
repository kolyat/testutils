#!/bin/bash


echo "= = = = = = = = = file"
file $1
echo
echo "= = = = = = = = = trid"
trid $1
echo
echo "= = = = = = = = = exiftool"
exiftool $1
echo
echo "= = = = = = = = = binwalk"
binwalk $1
echo
echo "= = = = = = = = = binwalk3"
binwalk3 -a $1
echo
echo "= = = = = = = = = foremost"
foremost -i $1
echo
