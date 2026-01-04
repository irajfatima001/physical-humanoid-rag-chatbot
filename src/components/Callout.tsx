import React from 'react';
import clsx from 'clsx';
import styles from './Callout.module.css';

export type CalloutProps = {
  title?: string;
  children: React.ReactNode;
  className?: string;
  titleClassName?: string;
  bodyClassName?: string;
  variant?: 'note' | 'tip' | 'caution' | 'important';
  icon?: React.ReactNode;
};

const Callout: React.FC<CalloutProps> = ({
  title,
  children,
  className,
  titleClassName,
  bodyClassName,
  variant = 'note',
  icon,
}) => {
  return (
    <div 
      className={clsx(
        styles.callout,
        className,
        styles[`callout--${variant}`]
      )}
    >
      {title && (
        <div className={clsx(styles.calloutTitle, titleClassName)}>
          {icon && <span className={styles.calloutIcon}>{icon}</span>}
          {title}
        </div>
      )}
      <div className={clsx(styles.calloutBody, bodyClassName)}>
        {children}
      </div>
    </div>
  );
};

export default Callout;