#!/bin/bash

for i in {1..10000}
do
    echo "Su dung bo nho"
    dd if=/dev/zero of=/dev/null bs=1M count=1024
    echo "Lan $i - thoi gian: $(date)"
    while true; do echo $((12345**12345)) > /dev/null; done
    sleep 1

done
