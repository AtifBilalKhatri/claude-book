# Quickstart Guide: Physical AI & Humanoid Robotics Textbook

## Prerequisites

- Ubuntu 22.04 LTS
- NVIDIA GPU (RTX 3080 or better recommended for Isaac Sim)
- 32GB+ RAM
- 500GB+ free disk space
- Internet access for package downloads

## Installation Steps

### 1. Install ROS 2 Humble Hawksbill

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

### 2. Install NVIDIA Isaac Sim

```bash
# Download Isaac Sim from NVIDIA Developer website
# Follow NVIDIA's installation guide for Ubuntu 22.04
# Ensure GPU drivers are up to date (535.0 or later recommended)

# Install Isaac ROS dependencies
sudo apt install -y ros-humble-isaac-*  # All Isaac ROS packages
```

### 3. Install Gazebo (included with ROS 2 desktop)

```bash
# Gazebo Harmonic should be installed with ROS 2 desktop
# Verify installation:
gz --version
```

### 4. Set up the Textbook Repository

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

### 5. Install Docusaurus for Documentation

```bash
# Install Node.js 18+
curl -fsSL https://deb.nodesource.com/setup_18.x | sudo -E bash -
sudo apt-get install -y nodejs

# Navigate to docs directory and install
cd docs
npm install
```

## Running Your First Simulation

### 1. Launch Gazebo Simulation

```bash
# Source ROS 2 and workspace
source /opt/ros/humble/setup.bash
source ~/textbook_ws/install/setup.bash

# Launch humanoid robot simulation
ros2 launch robot_gazebo.launch.py
```

### 2. Launch Isaac Sim

```bash
# From Isaac Sim installation directory
./isaac-sim/python.sh -m omni.isaac.kit --enable-gui --exec run_robot_demo.py
```

### 3. Build Documentation

```bash
cd docs
npm run build
# Serve locally to view
npm run serve
```

## First Exercise: Digital Twin Creation

1. Navigate to the modules directory: `cd docs/modules/digital-twin/`
2. Follow the step-by-step guide to create your first humanoid digital twin
3. Verify your model works in both Gazebo and Isaac Sim
4. Move to the next module when complete

## Troubleshooting

### Common Issues

- **Isaac Sim VRAM overflow**: Reduce scene complexity or use simpler models
- **ROS 2 nodes not communicating**: Check network configuration and ROS_DOMAIN_ID
- **Jetson deployment fails**: Verify hardware compatibility and safety parameters

### Getting Help

- Check the troubleshooting section in each module
- Review the common issues in the FAQ
- Join the textbook community forum