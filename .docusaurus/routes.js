import React from 'react';
import ComponentCreator from '@docusaurus/ComponentCreator';

export default [
  {
    path: '/__docusaurus/debug',
    component: ComponentCreator('/__docusaurus/debug', '5ff'),
    exact: true
  },
  {
    path: '/__docusaurus/debug/config',
    component: ComponentCreator('/__docusaurus/debug/config', '5ba'),
    exact: true
  },
  {
    path: '/__docusaurus/debug/content',
    component: ComponentCreator('/__docusaurus/debug/content', 'a2b'),
    exact: true
  },
  {
    path: '/__docusaurus/debug/globalData',
    component: ComponentCreator('/__docusaurus/debug/globalData', 'c3c'),
    exact: true
  },
  {
    path: '/__docusaurus/debug/metadata',
    component: ComponentCreator('/__docusaurus/debug/metadata', '156'),
    exact: true
  },
  {
    path: '/__docusaurus/debug/registry',
    component: ComponentCreator('/__docusaurus/debug/registry', '88c'),
    exact: true
  },
  {
    path: '/__docusaurus/debug/routes',
    component: ComponentCreator('/__docusaurus/debug/routes', '000'),
    exact: true
  },
  {
    path: '/about',
    component: ComponentCreator('/about', 'ca4'),
    exact: true
  },
  {
    path: '/blog',
    component: ComponentCreator('/blog', 'b2f'),
    exact: true
  },
  {
    path: '/blog/archive',
    component: ComponentCreator('/blog/archive', '182'),
    exact: true
  },
  {
    path: '/blog/authors',
    component: ComponentCreator('/blog/authors', '0b7'),
    exact: true
  },
  {
    path: '/blog/authors/all-sebastien-lorber-articles',
    component: ComponentCreator('/blog/authors/all-sebastien-lorber-articles', '4a1'),
    exact: true
  },
  {
    path: '/blog/authors/yangshun',
    component: ComponentCreator('/blog/authors/yangshun', 'a68'),
    exact: true
  },
  {
    path: '/blog/first-blog-post',
    component: ComponentCreator('/blog/first-blog-post', '89a'),
    exact: true
  },
  {
    path: '/blog/long-blog-post',
    component: ComponentCreator('/blog/long-blog-post', '9ad'),
    exact: true
  },
  {
    path: '/blog/mdx-blog-post',
    component: ComponentCreator('/blog/mdx-blog-post', 'e9f'),
    exact: true
  },
  {
    path: '/blog/tags',
    component: ComponentCreator('/blog/tags', '287'),
    exact: true
  },
  {
    path: '/blog/tags/docusaurus',
    component: ComponentCreator('/blog/tags/docusaurus', '704'),
    exact: true
  },
  {
    path: '/blog/tags/facebook',
    component: ComponentCreator('/blog/tags/facebook', '858'),
    exact: true
  },
  {
    path: '/blog/tags/hello',
    component: ComponentCreator('/blog/tags/hello', '299'),
    exact: true
  },
  {
    path: '/blog/tags/hola',
    component: ComponentCreator('/blog/tags/hola', '00d'),
    exact: true
  },
  {
    path: '/blog/welcome',
    component: ComponentCreator('/blog/welcome', 'd2b'),
    exact: true
  },
  {
    path: '/markdown-page',
    component: ComponentCreator('/markdown-page', '3d7'),
    exact: true
  },
  {
    path: '/search',
    component: ComponentCreator('/search', '5de'),
    exact: true
  },
  {
    path: '/search',
    component: ComponentCreator('/search', '822'),
    exact: true
  },
  {
    path: '/syllabus',
    component: ComponentCreator('/syllabus', '2f9'),
    exact: true
  },
  {
    path: '/',
    component: ComponentCreator('/', 'e5f'),
    exact: true
  },
  {
    path: '/',
    component: ComponentCreator('/', '643'),
    routes: [
      {
        path: '/',
        component: ComponentCreator('/', 'b88'),
        routes: [
          {
            path: '/tags',
            component: ComponentCreator('/tags', 'ce1'),
            exact: true
          },
          {
            path: '/tags/3-d',
            component: ComponentCreator('/tags/3-d', '422'),
            exact: true
          },
          {
            path: '/tags/about',
            component: ComponentCreator('/tags/about', '214'),
            exact: true
          },
          {
            path: '/tags/action',
            component: ComponentCreator('/tags/action', '2bc'),
            exact: true
          },
          {
            path: '/tags/actions',
            component: ComponentCreator('/tags/actions', '9ae'),
            exact: true
          },
          {
            path: '/tags/actuators',
            component: ComponentCreator('/tags/actuators', 'bbc'),
            exact: true
          },
          {
            path: '/tags/ai',
            component: ComponentCreator('/tags/ai', '144'),
            exact: true
          },
          {
            path: '/tags/ai-robotics',
            component: ComponentCreator('/tags/ai-robotics', '986'),
            exact: true
          },
          {
            path: '/tags/architecture',
            component: ComponentCreator('/tags/architecture', '851'),
            exact: true
          },
          {
            path: '/tags/basics',
            component: ComponentCreator('/tags/basics', '041'),
            exact: true
          },
          {
            path: '/tags/bibliography',
            component: ComponentCreator('/tags/bibliography', '587'),
            exact: true
          },
          {
            path: '/tags/bipedal',
            component: ComponentCreator('/tags/bipedal', '7a2'),
            exact: true
          },
          {
            path: '/tags/capstone',
            component: ComponentCreator('/tags/capstone', '835'),
            exact: true
          },
          {
            path: '/tags/cognition',
            component: ComponentCreator('/tags/cognition', 'f62'),
            exact: true
          },
          {
            path: '/tags/cognitive',
            component: ComponentCreator('/tags/cognitive', 'ef1'),
            exact: true
          },
          {
            path: '/tags/communication',
            component: ComponentCreator('/tags/communication', '2c1'),
            exact: true
          },
          {
            path: '/tags/computer-vision',
            component: ComponentCreator('/tags/computer-vision', 'ecd'),
            exact: true
          },
          {
            path: '/tags/control',
            component: ComponentCreator('/tags/control', '74f'),
            exact: true
          },
          {
            path: '/tags/conversational-robotics',
            component: ComponentCreator('/tags/conversational-robotics', 'e02'),
            exact: true
          },
          {
            path: '/tags/course-plan',
            component: ComponentCreator('/tags/course-plan', '74a'),
            exact: true
          },
          {
            path: '/tags/curriculum',
            component: ComponentCreator('/tags/curriculum', 'fee'),
            exact: true
          },
          {
            path: '/tags/development',
            component: ComponentCreator('/tags/development', '3ae'),
            exact: true
          },
          {
            path: '/tags/digital-twin',
            component: ComponentCreator('/tags/digital-twin', '049'),
            exact: true
          },
          {
            path: '/tags/domain-randomization',
            component: ComponentCreator('/tags/domain-randomization', 'a66'),
            exact: true
          },
          {
            path: '/tags/dynamics',
            component: ComponentCreator('/tags/dynamics', '841'),
            exact: true
          },
          {
            path: '/tags/education',
            component: ComponentCreator('/tags/education', '642'),
            exact: true
          },
          {
            path: '/tags/embodied-intelligence',
            component: ComponentCreator('/tags/embodied-intelligence', '1bd'),
            exact: true
          },
          {
            path: '/tags/environment',
            component: ComponentCreator('/tags/environment', '0ac'),
            exact: true
          },
          {
            path: '/tags/exercise',
            component: ComponentCreator('/tags/exercise', 'e50'),
            exact: true
          },
          {
            path: '/tags/exercises',
            component: ComponentCreator('/tags/exercises', '075'),
            exact: true
          },
          {
            path: '/tags/forward-kinematics',
            component: ComponentCreator('/tags/forward-kinematics', '377'),
            exact: true
          },
          {
            path: '/tags/gazebo',
            component: ComponentCreator('/tags/gazebo', '8f3'),
            exact: true
          },
          {
            path: '/tags/hardware',
            component: ComponentCreator('/tags/hardware', 'dfa'),
            exact: true
          },
          {
            path: '/tags/high-fidelity',
            component: ComponentCreator('/tags/high-fidelity', '2ae'),
            exact: true
          },
          {
            path: '/tags/hri',
            component: ComponentCreator('/tags/hri', 'd18'),
            exact: true
          },
          {
            path: '/tags/humanoid',
            component: ComponentCreator('/tags/humanoid', 'd47'),
            exact: true
          },
          {
            path: '/tags/integration',
            component: ComponentCreator('/tags/integration', '75a'),
            exact: true
          },
          {
            path: '/tags/interaction',
            component: ComponentCreator('/tags/interaction', 'e0f'),
            exact: true
          },
          {
            path: '/tags/introduction',
            component: ComponentCreator('/tags/introduction', 'a47'),
            exact: true
          },
          {
            path: '/tags/inverse-kinematics',
            component: ComponentCreator('/tags/inverse-kinematics', 'ca5'),
            exact: true
          },
          {
            path: '/tags/isaac',
            component: ComponentCreator('/tags/isaac', '58e'),
            exact: true
          },
          {
            path: '/tags/kinematics',
            component: ComponentCreator('/tags/kinematics', '8b5'),
            exact: true
          },
          {
            path: '/tags/learning',
            component: ComponentCreator('/tags/learning', 'fc4'),
            exact: true
          },
          {
            path: '/tags/learning-outcomes',
            component: ComponentCreator('/tags/learning-outcomes', '7ec'),
            exact: true
          },
          {
            path: '/tags/lesson',
            component: ComponentCreator('/tags/lesson', '317'),
            exact: true
          },
          {
            path: '/tags/llm',
            component: ComponentCreator('/tags/llm', '916'),
            exact: true
          },
          {
            path: '/tags/localization',
            component: ComponentCreator('/tags/localization', '579'),
            exact: true
          },
          {
            path: '/tags/locomotion',
            component: ComponentCreator('/tags/locomotion', 'cf9'),
            exact: true
          },
          {
            path: '/tags/machine-learning',
            component: ComponentCreator('/tags/machine-learning', '5b2'),
            exact: true
          },
          {
            path: '/tags/middleware',
            component: ComponentCreator('/tags/middleware', 'e36'),
            exact: true
          },
          {
            path: '/tags/modeling',
            component: ComponentCreator('/tags/modeling', '952'),
            exact: true
          },
          {
            path: '/tags/multi-module',
            component: ComponentCreator('/tags/multi-module', '9f3'),
            exact: true
          },
          {
            path: '/tags/multimodal',
            component: ComponentCreator('/tags/multimodal', '241'),
            exact: true
          },
          {
            path: '/tags/nav-2',
            component: ComponentCreator('/tags/nav-2', '4cd'),
            exact: true
          },
          {
            path: '/tags/navigation',
            component: ComponentCreator('/tags/navigation', '51d'),
            exact: true
          },
          {
            path: '/tags/nlp',
            component: ComponentCreator('/tags/nlp', '6bf'),
            exact: true
          },
          {
            path: '/tags/nodes',
            component: ComponentCreator('/tags/nodes', '495'),
            exact: true
          },
          {
            path: '/tags/nvidia',
            component: ComponentCreator('/tags/nvidia', '4e8'),
            exact: true
          },
          {
            path: '/tags/objectives',
            component: ComponentCreator('/tags/objectives', 'e15'),
            exact: true
          },
          {
            path: '/tags/omniverse',
            component: ComponentCreator('/tags/omniverse', '525'),
            exact: true
          },
          {
            path: '/tags/packages',
            component: ComponentCreator('/tags/packages', '09f'),
            exact: true
          },
          {
            path: '/tags/path-planning',
            component: ComponentCreator('/tags/path-planning', 'df6'),
            exact: true
          },
          {
            path: '/tags/perception',
            component: ComponentCreator('/tags/perception', 'f2e'),
            exact: true
          },
          {
            path: '/tags/physical-ai',
            component: ComponentCreator('/tags/physical-ai', 'c9b'),
            exact: true
          },
          {
            path: '/tags/physics',
            component: ComponentCreator('/tags/physics', '9a4'),
            exact: true
          },
          {
            path: '/tags/planning',
            component: ComponentCreator('/tags/planning', 'b1b'),
            exact: true
          },
          {
            path: '/tags/programming',
            component: ComponentCreator('/tags/programming', '4c2'),
            exact: true
          },
          {
            path: '/tags/python',
            component: ComponentCreator('/tags/python', 'e1c'),
            exact: true
          },
          {
            path: '/tags/real-world',
            component: ComponentCreator('/tags/real-world', '189'),
            exact: true
          },
          {
            path: '/tags/reasoning',
            component: ComponentCreator('/tags/reasoning', '2ca'),
            exact: true
          },
          {
            path: '/tags/references',
            component: ComponentCreator('/tags/references', 'e85'),
            exact: true
          },
          {
            path: '/tags/relevant',
            component: ComponentCreator('/tags/relevant', '6c8'),
            exact: true
          },
          {
            path: '/tags/requirements',
            component: ComponentCreator('/tags/requirements', 'fe8'),
            exact: true
          },
          {
            path: '/tags/resources',
            component: ComponentCreator('/tags/resources', '59d'),
            exact: true
          },
          {
            path: '/tags/robot-modeling',
            component: ComponentCreator('/tags/robot-modeling', '237'),
            exact: true
          },
          {
            path: '/tags/robotics',
            component: ComponentCreator('/tags/robotics', 'c5b'),
            exact: true
          },
          {
            path: '/tags/ros',
            component: ComponentCreator('/tags/ros', '419'),
            exact: true
          },
          {
            path: '/tags/ros-2',
            component: ComponentCreator('/tags/ros-2', 'dbb'),
            exact: true
          },
          {
            path: '/tags/safety',
            component: ComponentCreator('/tags/safety', '1bc'),
            exact: true
          },
          {
            path: '/tags/schedule',
            component: ComponentCreator('/tags/schedule', 'b1d'),
            exact: true
          },
          {
            path: '/tags/sensors',
            component: ComponentCreator('/tags/sensors', 'dce'),
            exact: true
          },
          {
            path: '/tags/services',
            component: ComponentCreator('/tags/services', 'a6e'),
            exact: true
          },
          {
            path: '/tags/simulation',
            component: ComponentCreator('/tags/simulation', 'fb4'),
            exact: true
          },
          {
            path: '/tags/speech',
            component: ComponentCreator('/tags/speech', '214'),
            exact: true
          },
          {
            path: '/tags/summary',
            component: ComponentCreator('/tags/summary', '22a'),
            exact: true
          },
          {
            path: '/tags/syllabus',
            component: ComponentCreator('/tags/syllabus', 'f43'),
            exact: true
          },
          {
            path: '/tags/tags',
            component: ComponentCreator('/tags/tags', '518'),
            exact: true
          },
          {
            path: '/tags/template',
            component: ComponentCreator('/tags/template', 'd19'),
            exact: true
          },
          {
            path: '/tags/textbook',
            component: ComponentCreator('/tags/textbook', '979'),
            exact: true
          },
          {
            path: '/tags/topics',
            component: ComponentCreator('/tags/topics', '8a1'),
            exact: true
          },
          {
            path: '/tags/transfer-learning',
            component: ComponentCreator('/tags/transfer-learning', '20f'),
            exact: true
          },
          {
            path: '/tags/unity',
            component: ComponentCreator('/tags/unity', '3a9'),
            exact: true
          },
          {
            path: '/tags/urdf',
            component: ComponentCreator('/tags/urdf', '68c'),
            exact: true
          },
          {
            path: '/tags/vision-language-action',
            component: ComponentCreator('/tags/vision-language-action', 'e44'),
            exact: true
          },
          {
            path: '/tags/visualization',
            component: ComponentCreator('/tags/visualization', 'fa7'),
            exact: true
          },
          {
            path: '/tags/vla',
            component: ComponentCreator('/tags/vla', '031'),
            exact: true
          },
          {
            path: '/tags/voice',
            component: ComponentCreator('/tags/voice', 'fc1'),
            exact: true
          },
          {
            path: '/tags/weekly-plan',
            component: ComponentCreator('/tags/weekly-plan', 'd39'),
            exact: true
          },
          {
            path: '/tags/xr',
            component: ComponentCreator('/tags/xr', '9fc'),
            exact: true
          },
          {
            path: '/',
            component: ComponentCreator('/', '3c0'),
            routes: [
              {
                path: '/about',
                component: ComponentCreator('/about', '936'),
                exact: true,
                sidebar: "textbookSidebar"
              },
              {
                path: '/capstone-exercise-autonomous-humanoid',
                component: ComponentCreator('/capstone-exercise-autonomous-humanoid', '81d'),
                exact: true,
                sidebar: "textbookSidebar"
              },
              {
                path: '/capstone-lesson-integration',
                component: ComponentCreator('/capstone-lesson-integration', 'cdd'),
                exact: true,
                sidebar: "textbookSidebar"
              },
              {
                path: '/capstone-project',
                component: ComponentCreator('/capstone-project', 'de9'),
                exact: true,
                sidebar: "textbookSidebar"
              },
              {
                path: '/gazebo-overview',
                component: ComponentCreator('/gazebo-overview', '39e'),
                exact: true,
                sidebar: "textbookSidebar"
              },
              {
                path: '/hardware-requirements-isaac',
                component: ComponentCreator('/hardware-requirements-isaac', 'f1b'),
                exact: true,
                sidebar: "textbookSidebar"
              },
              {
                path: '/hardware-requirements-ros2',
                component: ComponentCreator('/hardware-requirements-ros2', 'e67'),
                exact: true,
                sidebar: "textbookSidebar"
              },
              {
                path: '/hardware-requirements-simulation',
                component: ComponentCreator('/hardware-requirements-simulation', '3e7'),
                exact: true,
                sidebar: "textbookSidebar"
              },
              {
                path: '/hardware-requirements-vla',
                component: ComponentCreator('/hardware-requirements-vla', 'dc7'),
                exact: true,
                sidebar: "textbookSidebar"
              },
              {
                path: '/humanoid-robotics-overview',
                component: ComponentCreator('/humanoid-robotics-overview', '4f2'),
                exact: true,
                sidebar: "textbookSidebar"
              },
              {
                path: '/intro',
                component: ComponentCreator('/intro', 'eba'),
                exact: true,
                sidebar: "textbookSidebar"
              },
              {
                path: '/isaac-overview',
                component: ComponentCreator('/isaac-overview', 'd97'),
                exact: true,
                sidebar: "textbookSidebar"
              },
              {
                path: '/learning-outcomes',
                component: ComponentCreator('/learning-outcomes', '10d'),
                exact: true,
                sidebar: "textbookSidebar"
              },
              {
                path: '/lesson-template',
                component: ComponentCreator('/lesson-template', '8fa'),
                exact: true
              },
              {
                path: '/module-1-chapter-1-basics',
                component: ComponentCreator('/module-1-chapter-1-basics', '2fb'),
                exact: true,
                sidebar: "textbookSidebar"
              },
              {
                path: '/module-1-chapter-2-nodes-topics-services',
                component: ComponentCreator('/module-1-chapter-2-nodes-topics-services', '2c9'),
                exact: true,
                sidebar: "textbookSidebar"
              },
              {
                path: '/module-1-chapter-3-urdf-for-humanoids',
                component: ComponentCreator('/module-1-chapter-3-urdf-for-humanoids', '49d'),
                exact: true,
                sidebar: "textbookSidebar"
              },
              {
                path: '/module-1-chapter-4-ros2-python-integration',
                component: ComponentCreator('/module-1-chapter-4-ros2-python-integration', '0a7'),
                exact: true,
                sidebar: "textbookSidebar"
              },
              {
                path: '/module-1-exercise-1-pub-sub',
                component: ComponentCreator('/module-1-exercise-1-pub-sub', 'a7c'),
                exact: true,
                sidebar: "textbookSidebar"
              },
              {
                path: '/module-1-exercise-2-service',
                component: ComponentCreator('/module-1-exercise-2-service', 'a9d'),
                exact: true,
                sidebar: "textbookSidebar"
              },
              {
                path: '/module-1-exercises',
                component: ComponentCreator('/module-1-exercises', 'c00'),
                exact: true,
                sidebar: "textbookSidebar"
              },
              {
                path: '/module-1-lesson-1-ros2-intro',
                component: ComponentCreator('/module-1-lesson-1-ros2-intro', '1c5'),
                exact: true,
                sidebar: "textbookSidebar"
              },
              {
                path: '/module-1-lesson-2-nodes-topics',
                component: ComponentCreator('/module-1-lesson-2-nodes-topics', '915'),
                exact: true,
                sidebar: "textbookSidebar"
              },
              {
                path: '/module-1-lesson-3-services-actions',
                component: ComponentCreator('/module-1-lesson-3-services-actions', '302'),
                exact: true,
                sidebar: "textbookSidebar"
              },
              {
                path: '/module-1-lesson-4-parameters-launch',
                component: ComponentCreator('/module-1-lesson-4-parameters-launch', '853'),
                exact: true,
                sidebar: "textbookSidebar"
              },
              {
                path: '/module-1-references',
                component: ComponentCreator('/module-1-references', 'a95'),
                exact: true,
                sidebar: "textbookSidebar"
              },
              {
                path: '/module-1-ros2',
                component: ComponentCreator('/module-1-ros2', 'ad3'),
                exact: true,
                sidebar: "textbookSidebar"
              },
              {
                path: '/module-1-summary',
                component: ComponentCreator('/module-1-summary', 'bbf'),
                exact: true,
                sidebar: "textbookSidebar"
              },
              {
                path: '/module-2-chapter-1-gazebo-physics',
                component: ComponentCreator('/module-2-chapter-1-gazebo-physics', '08d'),
                exact: true,
                sidebar: "textbookSidebar"
              },
              {
                path: '/module-2-chapter-2-environment-building',
                component: ComponentCreator('/module-2-chapter-2-environment-building', 'bd8'),
                exact: true,
                sidebar: "textbookSidebar"
              },
              {
                path: '/module-2-chapter-3-sensor-simulation',
                component: ComponentCreator('/module-2-chapter-3-sensor-simulation', 'f2b'),
                exact: true,
                sidebar: "textbookSidebar"
              },
              {
                path: '/module-2-chapter-4-unity-high-fidelity',
                component: ComponentCreator('/module-2-chapter-4-unity-high-fidelity', '5b9'),
                exact: true,
                sidebar: "textbookSidebar"
              },
              {
                path: '/module-2-exercise-1-basic-robot-gazebo',
                component: ComponentCreator('/module-2-exercise-1-basic-robot-gazebo', '7eb'),
                exact: true,
                sidebar: "textbookSidebar"
              },
              {
                path: '/module-2-exercise-2-basic-robot-unity',
                component: ComponentCreator('/module-2-exercise-2-basic-robot-unity', 'f9f'),
                exact: true,
                sidebar: "textbookSidebar"
              },
              {
                path: '/module-2-exercise-3-sensor-integration',
                component: ComponentCreator('/module-2-exercise-3-sensor-integration', '56d'),
                exact: true,
                sidebar: "textbookSidebar"
              },
              {
                path: '/module-2-exercises',
                component: ComponentCreator('/module-2-exercises', '421'),
                exact: true,
                sidebar: "textbookSidebar"
              },
              {
                path: '/module-2-gazebo-unity',
                component: ComponentCreator('/module-2-gazebo-unity', '61e'),
                exact: true,
                sidebar: "textbookSidebar"
              },
              {
                path: '/module-2-lesson-1-digital-twins-intro',
                component: ComponentCreator('/module-2-lesson-1-digital-twins-intro', 'a83'),
                exact: true,
                sidebar: "textbookSidebar"
              },
              {
                path: '/module-2-lesson-2-gazebo-setup',
                component: ComponentCreator('/module-2-lesson-2-gazebo-setup', '81d'),
                exact: true,
                sidebar: "textbookSidebar"
              },
              {
                path: '/module-2-lesson-3-unity-setup',
                component: ComponentCreator('/module-2-lesson-3-unity-setup', 'db9'),
                exact: true,
                sidebar: "textbookSidebar"
              },
              {
                path: '/module-2-lesson-4-robot-modeling',
                component: ComponentCreator('/module-2-lesson-4-robot-modeling', 'c32'),
                exact: true,
                sidebar: "textbookSidebar"
              },
              {
                path: '/module-2-lesson-5-sensor-simulation',
                component: ComponentCreator('/module-2-lesson-5-sensor-simulation', 'c49'),
                exact: true,
                sidebar: "textbookSidebar"
              },
              {
                path: '/module-2-references',
                component: ComponentCreator('/module-2-references', '5c9'),
                exact: true,
                sidebar: "textbookSidebar"
              },
              {
                path: '/module-2-summary',
                component: ComponentCreator('/module-2-summary', '308'),
                exact: true,
                sidebar: "textbookSidebar"
              },
              {
                path: '/module-3-chapter-1-isaac-sim',
                component: ComponentCreator('/module-3-chapter-1-isaac-sim', '594'),
                exact: true,
                sidebar: "textbookSidebar"
              },
              {
                path: '/module-3-chapter-2-isaac-ros',
                component: ComponentCreator('/module-3-chapter-2-isaac-ros', '815'),
                exact: true,
                sidebar: "textbookSidebar"
              },
              {
                path: '/module-3-chapter-3-navigation-nav2',
                component: ComponentCreator('/module-3-chapter-3-navigation-nav2', 'a27'),
                exact: true,
                sidebar: "textbookSidebar"
              },
              {
                path: '/module-3-chapter-4-perception-ai',
                component: ComponentCreator('/module-3-chapter-4-perception-ai', '71f'),
                exact: true,
                sidebar: "textbookSidebar"
              },
              {
                path: '/module-3-exercise-1-object-detection',
                component: ComponentCreator('/module-3-exercise-1-object-detection', '0f1'),
                exact: true,
                sidebar: "textbookSidebar"
              },
              {
                path: '/module-3-exercise-2-path-planning',
                component: ComponentCreator('/module-3-exercise-2-path-planning', '31c'),
                exact: true,
                sidebar: "textbookSidebar"
              },
              {
                path: '/module-3-exercise-3-perception-to-action',
                component: ComponentCreator('/module-3-exercise-3-perception-to-action', '08d'),
                exact: true,
                sidebar: "textbookSidebar"
              },
              {
                path: '/module-3-exercises',
                component: ComponentCreator('/module-3-exercises', '841'),
                exact: true,
                sidebar: "textbookSidebar"
              },
              {
                path: '/module-3-lesson-1-isaac-intro',
                component: ComponentCreator('/module-3-lesson-1-isaac-intro', 'e19'),
                exact: true,
                sidebar: "textbookSidebar"
              },
              {
                path: '/module-3-lesson-2-isaac-ros',
                component: ComponentCreator('/module-3-lesson-2-isaac-ros', '732'),
                exact: true,
                sidebar: "textbookSidebar"
              },
              {
                path: '/module-3-lesson-3-perception-algorithms',
                component: ComponentCreator('/module-3-lesson-3-perception-algorithms', '767'),
                exact: true,
                sidebar: "textbookSidebar"
              },
              {
                path: '/module-3-lesson-4-planning-navigation',
                component: ComponentCreator('/module-3-lesson-4-planning-navigation', 'aff'),
                exact: true,
                sidebar: "textbookSidebar"
              },
              {
                path: '/module-3-lesson-5-control-systems',
                component: ComponentCreator('/module-3-lesson-5-control-systems', '17c'),
                exact: true,
                sidebar: "textbookSidebar"
              },
              {
                path: '/module-3-nvidia-isaac',
                component: ComponentCreator('/module-3-nvidia-isaac', 'bed'),
                exact: true,
                sidebar: "textbookSidebar"
              },
              {
                path: '/module-3-references',
                component: ComponentCreator('/module-3-references', '6cc'),
                exact: true,
                sidebar: "textbookSidebar"
              },
              {
                path: '/module-3-summary',
                component: ComponentCreator('/module-3-summary', '1f6'),
                exact: true,
                sidebar: "textbookSidebar"
              },
              {
                path: '/module-4-chapter-1-voice-to-action',
                component: ComponentCreator('/module-4-chapter-1-voice-to-action', 'b88'),
                exact: true,
                sidebar: "textbookSidebar"
              },
              {
                path: '/module-4-chapter-2-cognitive-planning-llms',
                component: ComponentCreator('/module-4-chapter-2-cognitive-planning-llms', 'af2'),
                exact: true,
                sidebar: "textbookSidebar"
              },
              {
                path: '/module-4-chapter-3-multimodal-control',
                component: ComponentCreator('/module-4-chapter-3-multimodal-control', 'd87'),
                exact: true,
                sidebar: "textbookSidebar"
              },
              {
                path: '/module-4-chapter-4-humanoid-capstone',
                component: ComponentCreator('/module-4-chapter-4-humanoid-capstone', 'e43'),
                exact: true,
                sidebar: "textbookSidebar"
              },
              {
                path: '/module-4-exercise-1-voice-command',
                component: ComponentCreator('/module-4-exercise-1-voice-command', 'b5a'),
                exact: true,
                sidebar: "textbookSidebar"
              },
              {
                path: '/module-4-exercise-2-object-recognition-voice',
                component: ComponentCreator('/module-4-exercise-2-object-recognition-voice', '083'),
                exact: true,
                sidebar: "textbookSidebar"
              },
              {
                path: '/module-4-exercise-3-complete-vla-system',
                component: ComponentCreator('/module-4-exercise-3-complete-vla-system', 'bbb'),
                exact: true,
                sidebar: "textbookSidebar"
              },
              {
                path: '/module-4-exercises',
                component: ComponentCreator('/module-4-exercises', '301'),
                exact: true,
                sidebar: "textbookSidebar"
              },
              {
                path: '/module-4-lesson-1-vla-intro',
                component: ComponentCreator('/module-4-lesson-1-vla-intro', '83e'),
                exact: true,
                sidebar: "textbookSidebar"
              },
              {
                path: '/module-4-lesson-2-language-understanding',
                component: ComponentCreator('/module-4-lesson-2-language-understanding', '745'),
                exact: true,
                sidebar: "textbookSidebar"
              },
              {
                path: '/module-4-lesson-3-visual-perception',
                component: ComponentCreator('/module-4-lesson-3-visual-perception', 'd16'),
                exact: true,
                sidebar: "textbookSidebar"
              },
              {
                path: '/module-4-lesson-4-action-execution',
                component: ComponentCreator('/module-4-lesson-4-action-execution', 'b13'),
                exact: true,
                sidebar: "textbookSidebar"
              },
              {
                path: '/module-4-lesson-5-multi-modal-integration',
                component: ComponentCreator('/module-4-lesson-5-multi-modal-integration', 'fd8'),
                exact: true,
                sidebar: "textbookSidebar"
              },
              {
                path: '/module-4-references',
                component: ComponentCreator('/module-4-references', 'cb4'),
                exact: true,
                sidebar: "textbookSidebar"
              },
              {
                path: '/module-4-summary',
                component: ComponentCreator('/module-4-summary', 'e18'),
                exact: true,
                sidebar: "textbookSidebar"
              },
              {
                path: '/module-4-vla',
                component: ComponentCreator('/module-4-vla', 'ebf'),
                exact: true,
                sidebar: "textbookSidebar"
              },
              {
                path: '/physical-ai-overview',
                component: ComponentCreator('/physical-ai-overview', '09a'),
                exact: true,
                sidebar: "textbookSidebar"
              },
              {
                path: '/references',
                component: ComponentCreator('/references', 'd25'),
                exact: true,
                sidebar: "textbookSidebar"
              },
              {
                path: '/ros2-overview',
                component: ComponentCreator('/ros2-overview', 'e11'),
                exact: true,
                sidebar: "textbookSidebar"
              },
              {
                path: '/simulation-overview',
                component: ComponentCreator('/simulation-overview', '86b'),
                exact: true,
                sidebar: "textbookSidebar"
              },
              {
                path: '/syllabus',
                component: ComponentCreator('/syllabus', 'd85'),
                exact: true,
                sidebar: "textbookSidebar"
              },
              {
                path: '/textbook-template',
                component: ComponentCreator('/textbook-template', '3cd'),
                exact: true
              },
              {
                path: '/tutorial-basics/congratulations',
                component: ComponentCreator('/tutorial-basics/congratulations', '855'),
                exact: true
              },
              {
                path: '/tutorial-basics/create-a-blog-post',
                component: ComponentCreator('/tutorial-basics/create-a-blog-post', 'af7'),
                exact: true
              },
              {
                path: '/tutorial-basics/create-a-document',
                component: ComponentCreator('/tutorial-basics/create-a-document', 'bd4'),
                exact: true
              },
              {
                path: '/tutorial-basics/create-a-page',
                component: ComponentCreator('/tutorial-basics/create-a-page', 'aed'),
                exact: true
              },
              {
                path: '/tutorial-basics/deploy-your-site',
                component: ComponentCreator('/tutorial-basics/deploy-your-site', 'f5a'),
                exact: true
              },
              {
                path: '/tutorial-basics/markdown-features',
                component: ComponentCreator('/tutorial-basics/markdown-features', '89e'),
                exact: true
              },
              {
                path: '/tutorial-extras/manage-docs-versions',
                component: ComponentCreator('/tutorial-extras/manage-docs-versions', 'e1f'),
                exact: true
              },
              {
                path: '/tutorial-extras/translate-your-site',
                component: ComponentCreator('/tutorial-extras/translate-your-site', 'dea'),
                exact: true
              },
              {
                path: '/unity-overview',
                component: ComponentCreator('/unity-overview', '6ac'),
                exact: true,
                sidebar: "textbookSidebar"
              },
              {
                path: '/vla-overview',
                component: ComponentCreator('/vla-overview', '5f8'),
                exact: true,
                sidebar: "textbookSidebar"
              },
              {
                path: '/week-01-introduction-to-physical-ai',
                component: ComponentCreator('/week-01-introduction-to-physical-ai', 'f01'),
                exact: true,
                sidebar: "textbookSidebar"
              },
              {
                path: '/week-02-embodied-intelligence',
                component: ComponentCreator('/week-02-embodied-intelligence', '2f3'),
                exact: true,
                sidebar: "textbookSidebar"
              },
              {
                path: '/week-03-ros2-architecture',
                component: ComponentCreator('/week-03-ros2-architecture', '641'),
                exact: true,
                sidebar: "textbookSidebar"
              },
              {
                path: '/week-04-ros2-packages-python',
                component: ComponentCreator('/week-04-ros2-packages-python', 'd67'),
                exact: true,
                sidebar: "textbookSidebar"
              },
              {
                path: '/week-05-ros2-actions-services',
                component: ComponentCreator('/week-05-ros2-actions-services', '9db'),
                exact: true,
                sidebar: "textbookSidebar"
              },
              {
                path: '/week-06-gazebo-setup',
                component: ComponentCreator('/week-06-gazebo-setup', '1d7'),
                exact: true,
                sidebar: "textbookSidebar"
              },
              {
                path: '/week-07-unity-visualization',
                component: ComponentCreator('/week-07-unity-visualization', 'ea4'),
                exact: true,
                sidebar: "textbookSidebar"
              },
              {
                path: '/week-08-nvidia-isaac-intro',
                component: ComponentCreator('/week-08-nvidia-isaac-intro', '55b'),
                exact: true,
                sidebar: "textbookSidebar"
              },
              {
                path: '/week-09-isaac-perception',
                component: ComponentCreator('/week-09-isaac-perception', 'ef0'),
                exact: true,
                sidebar: "textbookSidebar"
              },
              {
                path: '/week-10-sim2real-transfer',
                component: ComponentCreator('/week-10-sim2real-transfer', 'bc6'),
                exact: true,
                sidebar: "textbookSidebar"
              },
              {
                path: '/week-11-humanoid-kinematics',
                component: ComponentCreator('/week-11-humanoid-kinematics', 'faa'),
                exact: true,
                sidebar: "textbookSidebar"
              },
              {
                path: '/week-12-humanoid-interaction',
                component: ComponentCreator('/week-12-humanoid-interaction', 'ae4'),
                exact: true,
                sidebar: "textbookSidebar"
              },
              {
                path: '/week-13-conversational-robotics',
                component: ComponentCreator('/week-13-conversational-robotics', '8a4'),
                exact: true,
                sidebar: "textbookSidebar"
              },
              {
                path: '/week-by-week',
                component: ComponentCreator('/week-by-week', '902'),
                exact: true,
                sidebar: "textbookSidebar"
              }
            ]
          }
        ]
      }
    ]
  },
  {
    path: '*',
    component: ComponentCreator('*'),
  },
];
