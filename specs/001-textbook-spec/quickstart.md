# Quickstart Guide: Physical AI & Humanoid Robotics Textbook

## Prerequisites

Before starting with the Physical AI & Humanoid Robotics textbook, ensure you have:

- **Hardware**: Digital Twin Workstation with RTX 4070 Ti+ GPU or equivalent
- **Software**: 
  - Node.js 18+ and npm/yarn
  - Git version control system
  - Access to ROS2 (Humble Hawksbill or later)
  - Gazebo Garden or compatible simulator
  - Unity 2022.3+ (if covering Unity-based content)
  - NVIDIA Isaac ROS and Isaac Sim (with appropriate GPU drivers)
  - Python 3.8+ for ROS2 development

## Setup Process

1. **Clone the Repository**
   ```bash
   git clone [repository-url]
   cd [repository-name]
   ```

2. **Install Dependencies**
   ```bash
   npm install
   ```

3. **Start Development Server**
   ```bash
   npm start
   ```
   This will start the Docusaurus development server and open the textbook in your browser at `http://localhost:3000`.

## Getting Started with Content

1. **Module 1: The Robotic Nervous System (ROS2)**
   - Navigate to `/docs/module-1-ros2.md` in your editor
   - Follow the lessons sequentially, running code examples in your ROS2 environment
   - Complete the exercises at the end of each lesson

2. **Module 2: The Digital Twin (Gazebo & Unity)**
   - Access `/docs/module-2-gazebo-unity.md` 
   - Set up your simulation environment following the instructions
   - Practice creating digital twins of physical robots

3. **Module 3: The AI-Robot Brain (NVIDIA Isaac)**
   - Review `/docs/module-3-nvidia-isaac.md`
   - Set up Isaac ROS and Isaac Sim
   - Implement perception and control algorithms

4. **Module 4: Vision-Language-Action (LLMs + Robotics)**
   - Work through `/docs/module-4-vla.md`
   - Integrate language models with robotic systems
   - Build conversational AI capabilities

## Navigation Tips

- Use the sidebar to navigate between modules and lessons
- The search function (Ctrl+K) helps find specific concepts across all modules
- Code examples are syntax-highlighted and can be copied directly
- Links to external documentation and references are provided throughout

## Building for Production

To create a static build of the textbook:

```bash
npm run build
```

The built site will be in the `build/` directory and can be deployed to any static hosting service.

## Troubleshooting

- If you encounter issues with ROS2 environment setup, verify your installation with: `ros2 topic list`
- For Isaac-related errors, ensure your GPU drivers are properly installed
- For Docusaurus issues, try clearing the cache: `npx docusaurus clear`