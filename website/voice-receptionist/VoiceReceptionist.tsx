'use client';

import { useState, useEffect, useRef } from 'react';
import styles from './VoiceReceptionist.module.css';

/* ------------------------------------------------------------------ */
/*  Configuration — update these after provisioning                    */
/* ------------------------------------------------------------------ */
const PHONE_NUMBER = '+44 20 XXXX XXXX'; // Display format
const PHONE_NUMBER_TEL = '+4420XXXXXXXX';  // tel: link format
const LOOM_EMBED_URL = ''; // Add Loom embed URL when ready

/* ------------------------------------------------------------------ */
/*  Feature data                                                       */
/* ------------------------------------------------------------------ */
const FEATURES = [
  {
    icon: (
      <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="1.5" strokeLinecap="round" strokeLinejoin="round">
        <rect x="3" y="4" width="18" height="18" rx="2" ry="2" />
        <line x1="16" y1="2" x2="16" y2="6" />
        <line x1="8" y1="2" x2="8" y2="6" />
        <line x1="3" y1="10" x2="21" y2="10" />
        <path d="M8 14h.01M12 14h.01M16 14h.01M8 18h.01M12 18h.01" />
      </svg>
    ),
    title: 'Books, reschedules & cancels',
    description:
      'Amara handles appointment management in real time — checking availability, securing bookings, and processing changes without manual follow-up.',
  },
  {
    icon: (
      <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="1.5" strokeLinecap="round" strokeLinejoin="round">
        <circle cx="12" cy="12" r="10" />
        <polyline points="12 6 12 12 16 14" />
      </svg>
    ),
    title: 'Answers questions 24/7',
    description:
      'Service details, pricing, preparation instructions, aftercare guidance, and clinic policies — all answered accurately, any time of day.',
  },
  {
    icon: (
      <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="1.5" strokeLinecap="round" strokeLinejoin="round">
        <path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z" />
        <path d="M8 10h.01M12 10h.01M16 10h.01" />
      </svg>
    ),
    title: 'Sends SMS confirmations',
    description:
      'Booking confirmations, preparation reminders, and clinic details sent automatically by message — keeping every client informed.',
  },
];

/* ------------------------------------------------------------------ */
/*  Component                                                          */
/* ------------------------------------------------------------------ */
export default function VoiceReceptionist() {
  const [copied, setCopied] = useState(false);
  const sectionRef = useRef<HTMLElement>(null);
  const featureRefs = useRef<(HTMLDivElement | null)[]>([]);

  /* Intersection Observer for scroll animations */
  useEffect(() => {
    const observer = new IntersectionObserver(
      (entries) => {
        entries.forEach((entry) => {
          if (entry.isIntersecting) {
            entry.target.classList.add(styles.visible);
          }
        });
      },
      { threshold: 0.15, rootMargin: '0px 0px -40px 0px' }
    );

    const section = sectionRef.current;
    if (section) {
      const animatedEls = section.querySelectorAll(`.${styles.animate}`);
      animatedEls.forEach((el) => observer.observe(el));
    }

    return () => observer.disconnect();
  }, []);

  /* Copy phone number to clipboard */
  const handleCopy = async () => {
    try {
      await navigator.clipboard.writeText(PHONE_NUMBER_TEL);
      setCopied(true);
      setTimeout(() => setCopied(false), 2000);
    } catch {
      // Fallback — select text
    }
  };

  return (
    <section
      ref={sectionRef}
      id="voice-receptionist"
      className={styles.section}
    >
      {/* Decorative top bar */}
      <div className={styles.topBar} />

      <div className={styles.container}>
        {/* ---- Label ---- */}
        <div className={`${styles.label} ${styles.animate}`}>
          <span className={styles.labelDot} />
          AI VOICE RECEPTIONIST
        </div>

        {/* ---- Heading ---- */}
        <h2 className={`${styles.heading} ${styles.animate}`}>
          Meet Amara
        </h2>
        <p className={`${styles.subheading} ${styles.animate}`}>
          Your 24/7 AI receptionist for Clear Skin
        </p>
        <p className={`${styles.intro} ${styles.animate}`}>
          Call the number below and experience it live. Amara answers calls,
          handles bookings, explains treatments, and sends confirmations — all
          in Clear Skin&apos;s calm, clinical tone of voice.
        </p>

        {/* ---- Phone CTA ---- */}
        <div className={`${styles.phoneCta} ${styles.animate}`}>
          <a
            href={`tel:${PHONE_NUMBER_TEL}`}
            className={styles.phoneNumber}
            aria-label={`Call Clear Skin at ${PHONE_NUMBER}`}
          >
            <svg
              className={styles.phoneIcon}
              viewBox="0 0 24 24"
              fill="none"
              stroke="currentColor"
              strokeWidth="2"
              strokeLinecap="round"
              strokeLinejoin="round"
            >
              <path d="M22 16.92v3a2 2 0 0 1-2.18 2 19.79 19.79 0 0 1-8.63-3.07 19.5 19.5 0 0 1-6-6 19.79 19.79 0 0 1-3.07-8.67A2 2 0 0 1 4.11 2h3a2 2 0 0 1 2 1.72 12.84 12.84 0 0 0 .7 2.81 2 2 0 0 1-.45 2.11L8.09 9.91a16 16 0 0 0 6 6l1.27-1.27a2 2 0 0 1 2.11-.45 12.84 12.84 0 0 0 2.81.7A2 2 0 0 1 22 16.92z" />
            </svg>
            {PHONE_NUMBER}
          </a>

          <button
            onClick={handleCopy}
            className={styles.copyButton}
            aria-label="Copy phone number"
          >
            {copied ? (
              <>
                <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round" className={styles.copyIcon}>
                  <polyline points="20 6 9 17 4 12" />
                </svg>
                Copied
              </>
            ) : (
              <>
                <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round" className={styles.copyIcon}>
                  <rect x="9" y="9" width="13" height="13" rx="2" ry="2" />
                  <path d="M5 15H4a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h9a2 2 0 0 1 2 2v1" />
                </svg>
                Copy
              </>
            )}
          </button>
        </div>

        {/* ---- Call Now button ---- */}
        <a
          href={`tel:${PHONE_NUMBER_TEL}`}
          className={`${styles.callButton} ${styles.animate}`}
        >
          <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round" className={styles.callButtonIcon}>
            <path d="M22 16.92v3a2 2 0 0 1-2.18 2 19.79 19.79 0 0 1-8.63-3.07 19.5 19.5 0 0 1-6-6 19.79 19.79 0 0 1-3.07-8.67A2 2 0 0 1 4.11 2h3a2 2 0 0 1 2 1.72 12.84 12.84 0 0 0 .7 2.81 2 2 0 0 1-.45 2.11L8.09 9.91a16 16 0 0 0 6 6l1.27-1.27a2 2 0 0 1 2.11-.45 12.84 12.84 0 0 0 2.81.7A2 2 0 0 1 22 16.92z" />
          </svg>
          Call now
        </a>

        {/* ---- Feature cards ---- */}
        <div className={styles.features}>
          {FEATURES.map((feature, index) => (
            <div
              key={index}
              ref={(el) => { featureRefs.current[index] = el; }}
              className={`${styles.featureCard} ${styles.animate}`}
              style={{ transitionDelay: `${index * 120}ms` }}
            >
              <div className={styles.featureIcon}>{feature.icon}</div>
              <h3 className={styles.featureTitle}>{feature.title}</h3>
              <p className={styles.featureDescription}>{feature.description}</p>
            </div>
          ))}
        </div>

        {/* ---- Video embed / placeholder ---- */}
        <div className={`${styles.videoSection} ${styles.animate}`}>
          <div className={styles.videoLabel}>
            <span className={styles.labelDot} />
            DEMO WALKTHROUGH
          </div>

          {LOOM_EMBED_URL ? (
            <div className={styles.videoEmbed}>
              <iframe
                src={LOOM_EMBED_URL}
                frameBorder="0"
                allowFullScreen
                title="Clear Skin AI Receptionist Demo"
                className={styles.videoIframe}
              />
            </div>
          ) : (
            <div className={styles.videoPlaceholder}>
              <div className={styles.playButton}>
                <svg viewBox="0 0 24 24" fill="currentColor">
                  <polygon points="5 3 19 12 5 21 5 3" />
                </svg>
              </div>
              <p className={styles.videoPlaceholderText}>
                Demo recording coming soon
              </p>
              <p className={styles.videoPlaceholderSub}>
                A 90-second walkthrough of a live call with Amara — booking an
                appointment and receiving an SMS confirmation.
              </p>
            </div>
          )}
        </div>

        {/* ---- How it works ---- */}
        <div className={`${styles.howItWorks} ${styles.animate}`}>
          <h3 className={styles.howTitle}>How it works</h3>
          <div className={styles.steps}>
            {[
              { num: '01', text: 'A client calls your clinic number' },
              { num: '02', text: 'Amara answers — warm, informed, and ready' },
              { num: '03', text: 'She checks availability and books in real time' },
              { num: '04', text: 'The client receives an SMS confirmation instantly' },
            ].map((step) => (
              <div key={step.num} className={styles.step}>
                <span className={styles.stepNum}>{step.num}</span>
                <span className={styles.stepText}>{step.text}</span>
              </div>
            ))}
          </div>
        </div>
      </div>
    </section>
  );
}
