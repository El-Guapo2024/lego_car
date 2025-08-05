FROM ubuntu:24.04

# Set environment variables
ENV DEBIAN_FRONTEND=noninteractive

# Install dependencies
RUN apt-get update && apt-get install -y \
    build-essential git libopencv-dev wget file cmake pkg-config python3 python3-pip && \
    apt-get clean

# Set working directory
WORKDIR /workspace

# Clone Darknet
RUN git clone https://github.com/hank-ai/darknet.git
