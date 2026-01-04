import type {ReactNode} from 'react';
import clsx from 'clsx';
import Layout from '@theme/Layout';
import Heading from '@theme/Heading';
import styles from './index.module.css';

function SyllabusHeader() {
  return (
    <header className={clsx('hero hero--primary', styles.heroBanner)}>
      <div className="container">
        <Heading as="h1" className="hero__title">
          Course Syllabus
        </Heading>
        <p className="hero__subtitle">Physical AI & Humanoid Robotics</p>
      </div>
    </header>
  );
}

export default function Syllabus(): ReactNode {
  return (
    <Layout
      title="Course Syllabus"
      description="Syllabus for Physical AI & Humanoid Robotics course">
      <SyllabusHeader />
      <main className="container">
        <section className={styles.syllabusSection}>
          <div className="row">
            <div className="col col--12">
              <h2>Course Information</h2>
              <p><strong>Course Title:</strong> Physical AI & Humanoid Robotics</p>
              <p><strong>Duration:</strong> 13 weeks</p>
              <p><strong>Prerequisites:</strong> Basic programming, linear algebra, introductory robotics</p>
              
              <h2>Course Modules</h2>
              <div className="table-container">
                <table>
                  <thead>
                    <tr>
                      <th>Week</th>
                      <th>Module</th>
                      <th>Topics</th>
                      <th>Learning Outcomes</th>
                    </tr>
                  </thead>
                  <tbody>
                    <tr>
                      <td>1-3</td>
                      <td>Robotic Nervous System (ROS2)</td>
                      <td>Nodes, Topics, Services, Actions, Parameters</td>
                      <td>Students can implement publisher-subscriber communication</td>
                    </tr>
                    <tr>
                      <td>4-6</td>
                      <td>Digital Twin (Gazebo & Unity)</td>
                      <td>Simulation environments, robot modeling, sensor simulation</td>
                      <td>Students can create accurate digital twins with realistic physics</td>
                    </tr>
                    <tr>
                      <td>7-9</td>
                      <td>AI-Robot Brain (NVIDIA Isaac)</td>
                      <td>Perception, planning, control algorithms</td>
                      <td>Students can implement perception-to-action pipelines</td>
                    </tr>
                    <tr>
                      <td>10-12</td>
                      <td>Vision-Language-Action (VLA)</td>
                      <td>Multi-modal AI, conversational robotics</td>
                      <td>Students can create embodied conversational agents</td>
                    </tr>
                    <tr>
                      <td>13</td>
                      <td>Capstone Project</td>
                      <td>Integration of all modules</td>
                      <td>Students demonstrate autonomous humanoid robot completing tasks</td>
                    </tr>
                  </tbody>
                </table>
              </div>
              
              <h2>Assessment</h2>
              <ul>
                <li>ROS 2 project</li>
                <li>Gazebo simulation project</li>
                <li>Isaac perception pipeline</li>
                <li>Final simulated humanoid with conversational AI</li>
              </ul>
              
              <h2>Learning Outcomes</h2>
              <ul>
                <li>Students can design and simulate humanoid robots</li>
                <li>Master ROS2, Gazebo, Unity, and NVIDIA Isaac</li>
                <li>Integrate voice commands and multi-modal AI interaction</li>
                <li>Demonstrate a fully simulated humanoid executing tasks</li>
                <li>All exercises verified against real-world robotics constraints</li>
              </ul>
            </div>
          </div>
        </section>
      </main>
    </Layout>
  );
}