FROM ubuntu:22.04
ENV DEBIAN_FRONTEND=noninteractive
RUN apt-get update && apt-get install -y --no-install-recommends \
      build-essential clang lld cmake git git-lfs curl wget ca-certificates \
      python3 python3-pip xdg-user-dirs sudo unzip zip \
      libssl-dev libxml2-dev uuid-dev zlib1g-dev libncurses5 \
      libsdl2-dev libvulkan1 mesa-vulkan-drivers vulkan-tools \
      libgl1-mesa-dev libglu1-mesa-dev libx11-dev libxcursor-dev \
      libxrandr-dev libxinerama-dev libxi-dev libfreetype6-dev \
    && rm -rf /var/lib/apt/lists/*
# dotnet is bundled in Engine/Binaries/ThirdParty/DotNet; UBT/GitDependencies use it.
RUN useradd -m -u 1000 -s /bin/bash builder && echo "builder ALL=(ALL) NOPASSWD:ALL" >> /etc/sudoers
USER builder
WORKDIR /ue
CMD ["/bin/bash"]
