import React from 'react';
import clsx from 'clsx';
import styles from './ModuleCard.module.css';

export type ModuleCardProps = {
  title: string;
  description?: string;
  children?: React.ReactNode;
  className?: string;
  headerClassName?: string;
  bodyClassName?: string;
  footer?: React.ReactNode;
  footerClassName?: string;
  variant?: 'primary' | 'secondary' | 'success' | 'warning' | 'danger';
};

const ModuleCard: React.FC<ModuleCardProps> = ({
  title,
  description,
  children,
  className,
  headerClassName,
  bodyClassName,
  footer,
  footerClassName,
  variant = 'primary',
}) => {
  return (
    <div 
      className={clsx(
        styles.moduleCard,
        className,
        styles[`moduleCard--${variant}`]
      )}
    >
      <div className={clsx(styles.moduleCardHeader, headerClassName)}>
        <h3 className={styles.moduleCardTitle}>{title}</h3>
        {description && <p className={styles.moduleCardDescription}>{description}</p>}
      </div>
      <div className={clsx(styles.moduleCardBody, bodyClassName)}>
        {children}
      </div>
      {footer && (
        <div className={clsx(styles.moduleCardFooter, footerClassName)}>
          {footer}
        </div>
      )}
    </div>
  );
};

export default ModuleCard;