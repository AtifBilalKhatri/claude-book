# Setup Guide

This guide will help you set up your development environment for the Physical AI & Humanoid Robotics textbook.

## Prerequisites

Before starting, ensure you have the following:

- Ubuntu 22.04 LTS
- NVIDIA GPU (RTX 3080 or better recommended for Isaac Sim)
- 32GB+ RAM
- 500GB+ free disk space
- Internet access for package downloads

## 1. Install ROS 2 Humble Hawksbill

```bash
# Set locale
sudo locale-gen en_US en_US.UTF-8
sudo update-locale LC_ALL=en_US.UTF-8 LANG=en_US.UTF-8
export LANG=en_US.UTF-8

# Add ROS 2 apt repository
sudo apt update && sudo apt install -y curl gnupg lsb-release
sudo curl -sSL https://raw.githubusercontent.com/ros/rosdistro/master/ros.key -o /usr/share/keyrings/ros-archive-keyring.gpg

echo "deb [arch=$(dpkg --print-architecture) signed-by=/usr/share/keyrings/ros-archive-keyring.gpg] http://packages.ros.org/ros2/ubuntu $(source /etc/os-release && echo $UBUNTU_CODENAME) main" | sudo tee /etc/apt/sources.list.d/ros2.list > /dev/null

# Install ROS 2 packages
sudo apt update
sudo apt install -y ros-humble-desktop
sudo apt install -y python3-colcon-common-extensions
sudo apt install -y python3-rosdep
sudo rosdep init
rosdep update

# Source ROS 2
echo "source /opt/ros/humble/setup.bash" >> ~/.bashrc
source ~/.bashrc
```

## 2. Install NVIDIA Isaac Sim

1. Register as an NVIDIA Developer
2. Download Isaac Sim from the NVIDIA Developer website
3. Follow the installation guide for Ubuntu 22.04
4. Ensure your GPU drivers are up to date (535.0 or later recommended)

## 3. Install Python Dependencies

```bash
pip3 install -r requirements.txt
```

## 4. Install Node.js and Docusaurus

```bash
# Install Node.js 18+
curl -fsSL https://deb.nodesource.com/setup_18.x | sudo -E bash -
sudo apt-get install -y nodejs

# Install Docusaurus
cd docs
npm install
```

## 5. Set up the Textbook Repository

```bash
# Clone the textbook repository
git clone <repository-url>
cd <repository-name>

# Install Python dependencies
pip3 install -r requirements.txt

# Set up ROS 2 workspace
mkdir -p ~/textbook_ws/src
cd ~/textbook_ws
colcon build
source install/setup.bash
```

## 6. Verify Installation

To verify that everything is working correctly:

1. Launch Gazebo:
   ```bash
   gz sim
   ```

2. Test ROS 2:
   ```bash
   ros2 topic list
   ```

3. Build documentation:
   ```bash
   cd docs
   npm run build
   ```

## Next Steps

After completing the setup, proceed to:

1. [Digital Twin Module](./modules/digital-twin/intro.md) - Learn to create digital twins
2. [ROS Control Module](./modules/ros-control/intro.md) - Implement control systems
3. [VLA Pipeline Module](./modules/vla/intro.md) - Develop voice-controlled systems