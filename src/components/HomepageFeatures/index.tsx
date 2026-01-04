import type {ReactNode} from 'react';
import clsx from 'clsx';
import Link from '@docusaurus/Link';
import Heading from '@theme/Heading';
import styles from './styles.module.css';

type ModuleItem = {
  title: string;
  emoji: string;
  description: ReactNode;
  to: string;
};

const ModuleList: ModuleItem[] = [
  {
    title: 'Module 1: ROS2',
    emoji: '🤖',
    description: 'Master the ROS 2 robotic nervous system, including nodes, topics, services, actions, and humanoid control foundations.',
    to: '/module-1-ros2',
  },
  {
    title: 'Module 2: Gazebo & Unity',
    emoji: '🎮',
    description: 'Build digital twin environments using Gazebo and Unity to simulate physics, sensors, environments, and humanoid behavior.',
    to: '/module-2-gazebo-unity',
  },
  {
    title: 'Module 3: NVIDIA Isaac',
    emoji: '🧠',
    description: 'Use NVIDIA Isaac Sim and Isaac ROS for GPU-accelerated perception, navigation, synthetic data, and AI-robot intelligence.',
    to: '/module-3-nvidia-isaac',
  },
  {
    title: 'Module 4: Vision-Language-Action',
    emoji: '👁️',
    description: 'Integrate vision, language, and action pipelines to enable autonomous humanoids that understand and execute human commands.',
    to: '/module-4-vla',
  },
];

function ModuleCard({title, emoji, description, to}: ModuleItem) {
  return (
    <div className={clsx('col col--3', styles.moduleCard)}>
      <Link to={to} className={styles.moduleCardLink}>
        <div className={styles.moduleCardInner}>
          <div className={styles.emoji}>{emoji}</div>
          <Heading as="h3" className={styles.moduleTitle}>{title}</Heading>
          <p className={styles.moduleDescription}>{description}</p>
          <div className={styles.readMore}>Explore →</div>
        </div>
      </Link>
    </div>
  );
}

export default function HomepageFeatures(): ReactNode {
  return (
    <section className={styles.modulesSection}>
      <div className="container">
        <div className={styles.sectionHeader}>
          <Heading as="h2">Explore Course Modules</Heading>
          <p>Dive into specialized topics to master Physical AI & Humanoid Robotics</p>
        </div>
        <div className="row">
          {ModuleList.map((props, idx) => (
            <ModuleCard key={idx} {...props} />
          ))}
        </div>
      </div>
    </section>
  );
}
