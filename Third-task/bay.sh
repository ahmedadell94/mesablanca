#!/bin/bash

# Set the server and port to check
IPLIST=("devops-node1")
port="22"

# Perform the telnet connection
for server in ${IPLIST[@]}; do
timeout 3 nc -z $server $port > /dev/null 2>&1
exit_code=$?

# Check the exit code
if [ $? -eq 0 ]; then
    echo "Server $server is up."
else
    echo "Server $server is down."
fi

done