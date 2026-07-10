#!/bin/bash

docker exec kafka kafka-topics \
--create \
--topic rides \
--bootstrap-server localhost:9092 \
--partitions 3 \
--replication-factor 1
