import type {ReactNode} from 'react';
import clsx from 'clsx';
import Link from '@docusaurus/Link';
import useDocusaurusContext from '@docusaurus/useDocusaurusContext';
import Layout from '@theme/Layout';
import HomepageFeatures from '@site/src/components/HomepageFeatures';
import Heading from '@theme/Heading';

import styles from './index.module.css';

function HomepageHeader() {
  const {siteConfig} = useDocusaurusContext();
  return (
    <header className={clsx(styles.heroBanner)}>
      <div className={styles.heroOverlay}></div>
      <div className="container">
        <div className={styles.heroInner}>
          <Heading as="h1" className={styles.heroTitle}>
            {siteConfig.title}
          </Heading>
          <p className={styles.heroSubtitle}>
            Mastering embodied intelligence through robotics, AI, and simulation.
            This comprehensive textbook covers the essential concepts of Physical AI and Humanoid Robotics,
            from fundamental ROS2 principles to advanced NVIDIA Isaac and Vision-Language-Action systems.
          </p>
          <div className={styles.buttons}>
            <Link
              className="button button--primary button--lg"
              to="/intro">
              Start Reading the Textbook →
            </Link>
            <Link
              className="button button--secondary button--lg"
              to="/syllabus">
              View Syllabus
            </Link>
          </div>
        </div>
      </div>
    </header>
  );
}

export default function Home(): ReactNode {
  const {siteConfig} = useDocusaurusContext();
  return (
    <Layout
      title={`Home - ${siteConfig.title}`}
      description="Physical AI & Humanoid Robotics Textbook - Comprehensive course on embodied intelligence, ROS2, simulation, and AI robotics">
      <HomepageHeader />
      <main>
        <HomepageFeatures />
      </main>
    </Layout>
  );
}
