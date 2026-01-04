import type {SidebarsConfig} from '@docusaurus/plugin-content-docs';

// This runs in Node.js - Don't use client-side code here (browser APIs, JSX...)

/**
 * Creating a sidebar enables you to:
 - create an ordered group of docs
 - render a sidebar for each doc of that group
 - provide next/previous navigation

 The sidebars can be generated from the filesystem, or explicitly defined here.

 Create as many sidebars as you want.
 */
const sidebars: SidebarsConfig = {
  // By default, Docusaurus generates a sidebar from the docs folder structure
  textbookSidebar: [
    {
      type: 'category',
      label: 'Introduction',
      items: [
        'intro',
        'about',
        'syllabus',
        'learning-outcomes',
        'physical-ai-overview',
        'humanoid-robotics-overview',
        'simulation-overview',
        'ros2-overview',
        'gazebo-overview',
        'unity-overview',
        'isaac-overview',
        'vla-overview',
        'references'
      ],
      collapsed: false,
    },
    {
      type: 'category',
      label: 'Week-by-Week Curriculum',
      items: [
        'week-by-week',
        'week-01-introduction-to-physical-ai',
        'week-02-embodied-intelligence',
        'week-03-ros2-architecture',
        'week-04-ros2-packages-python',
        'week-05-ros2-actions-services',
        'week-06-gazebo-setup',
        'week-07-unity-visualization',
        'week-08-nvidia-isaac-intro',
        'week-09-isaac-perception',
        'week-10-sim2real-transfer',
        'week-11-humanoid-kinematics',
        'week-12-humanoid-interaction',
        'week-13-conversational-robotics'
      ],
      collapsed: false,
    },
    {
      type: 'category',
      label: 'Module 1: Robotic Nervous System (ROS2)',
      items: [
        'module-1-ros2',
        'module-1-chapter-1-basics',
        'module-1-chapter-2-nodes-topics-services',
        'module-1-chapter-3-urdf-for-humanoids',
        'module-1-chapter-4-ros2-python-integration',
        'module-1-lesson-1-ros2-intro',
        'module-1-lesson-2-nodes-topics',
        'module-1-lesson-3-services-actions',
        'module-1-lesson-4-parameters-launch',
        'module-1-exercise-1-pub-sub',
        'module-1-exercise-2-service',
        'module-1-exercises',
        'module-1-summary',
        'module-1-references',
        'hardware-requirements-ros2'
      ],
      collapsed: false,
    },
    {
      type: 'category',
      label: 'Module 2: Digital Twin (Gazebo & Unity)',
      items: [
        'module-2-gazebo-unity',
        'module-2-chapter-1-gazebo-physics',
        'module-2-chapter-2-environment-building',
        'module-2-chapter-3-sensor-simulation',
        'module-2-chapter-4-unity-high-fidelity',
        'module-2-lesson-1-digital-twins-intro',
        'module-2-lesson-2-gazebo-setup',
        'module-2-lesson-3-unity-setup',
        'module-2-lesson-4-robot-modeling',
        'module-2-lesson-5-sensor-simulation',
        'module-2-exercise-1-basic-robot-gazebo',
        'module-2-exercise-2-basic-robot-unity',
        'module-2-exercise-3-sensor-integration',
        'module-2-exercises',
        'module-2-summary',
        'module-2-references',
        'hardware-requirements-simulation'
      ],
      collapsed: false,
    },
    {
      type: 'category',
      label: 'Module 3: AI-Robot Brain (NVIDIA Isaac)',
      items: [
        'module-3-nvidia-isaac',
        'module-3-chapter-1-isaac-sim',
        'module-3-chapter-2-isaac-ros',
        'module-3-chapter-3-navigation-nav2',
        'module-3-chapter-4-perception-ai',
        'module-3-lesson-1-isaac-intro',
        'module-3-lesson-2-isaac-ros',
        'module-3-lesson-3-perception-algorithms',
        'module-3-lesson-4-planning-navigation',
        'module-3-lesson-5-control-systems',
        'module-3-exercise-1-object-detection',
        'module-3-exercise-2-path-planning',
        'module-3-exercise-3-perception-to-action',
        'module-3-exercises',
        'module-3-summary',
        'module-3-references',
        'hardware-requirements-isaac'
      ],
      collapsed: false,
    },
    {
      type: 'category',
      label: 'Module 4: Vision-Language-Action (VLA)',
      items: [
        'module-4-vla',
        'module-4-chapter-1-voice-to-action',
        'module-4-chapter-2-cognitive-planning-llms',
        'module-4-chapter-3-multimodal-control',
        'module-4-chapter-4-humanoid-capstone',
        'module-4-lesson-1-vla-intro',
        'module-4-lesson-2-language-understanding',
        'module-4-lesson-3-visual-perception',
        'module-4-lesson-4-action-execution',
        'module-4-lesson-5-multi-modal-integration',
        'module-4-exercise-1-voice-command',
        'module-4-exercise-2-object-recognition-voice',
        'module-4-exercise-3-complete-vla-system',
        'module-4-exercises',
        'module-4-summary',
        'module-4-references',
        'hardware-requirements-vla'
      ],
      collapsed: false,
    },
    {
      type: 'category',
      label: 'Capstone Project',
      items: [
        'capstone-project',
        'capstone-lesson-integration',
        'capstone-exercise-autonomous-humanoid'
      ],
      collapsed: false,
    }
  ],
};

export default sidebars;
