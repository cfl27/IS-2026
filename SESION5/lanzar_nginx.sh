#!/bin/bash

cd "$(dirname "$0")" || exit 1

docker run -d \
  --name nginx-video5 \
  -p 8080:80 \
  -v "$(pwd)/html:/usr/share/nginx/html:ro" \
  nginx:latest