import type {ReactNode} from 'react';
import clsx from 'clsx';
import Layout from '@theme/Layout';
import Heading from '@theme/Heading';
import styles from './index.module.css';

function AboutHeader() {
  return (
    <header className={clsx('hero hero--primary', styles.heroBanner)}>
      <div className="container">
        <Heading as="h1" className="hero__title">
          About This Textbook
        </Heading>
        <p className="hero__subtitle">AI-Native Textbook - Physical AI & Humanoid Robotics</p>
      </div>
    </header>
  );
}

export default function About(): ReactNode {
  return (
    <Layout
      title="About This Textbook"
      description="Learn about the Physical AI & Humanoid Robotics textbook">
      <AboutHeader />
      <main className="container">
        <section className={styles.aboutSection}>
          <div className="row">
            <div className="col col--6">
              <h2>Course Overview</h2>
              <p>
                This textbook covers the intersection of artificial intelligence and robotics, 
                focusing on embodied intelligence that bridges digital brains with physical bodies. 
                Students will learn to design and implement systems for humanoid robots operating 
                in the real, physical world.
              </p>
              
              <h2>Learning Path</h2>
              <p>
                The course follows a 13-week structure covering:
              </p>
              <ul>
                <li>The Robotic Nervous System (ROS2)</li>
                <li>The Digital Twin (Gazebo & Unity)</li>
                <li>The AI-Robot Brain (NVIDIA Isaac)</li>
                <li>Vision-Language-Action Systems (LLMs + Robotics)</li>
              </ul>
            </div>
            <div className="col col--6">
              <h2>Target Audience</h2>
              <p>
                Undergraduate and graduate students learning Physical AI, ROS2, Gazebo, 
                NVIDIA Isaac, and GPT-based conversational robotics.
              </p>
              
              <h2>Prerequisites</h2>
              <ul>
                <li>Basic programming experience</li>
                <li>Familiarity with linear algebra and calculus</li>
                <li>Introductory knowledge of robotics concepts</li>
              </ul>
            </div>
          </div>
        </section>
      </main>
    </Layout>
  );
}