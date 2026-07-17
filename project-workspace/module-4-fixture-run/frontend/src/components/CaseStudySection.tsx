"use client";

import { motion } from "framer-motion";

interface CaseStudySectionProps {
  title: string;
  caption: string;
  imageAlt: string;
}

export function CaseStudySection({ title, caption, imageAlt }: CaseStudySectionProps) {
  return (
    <section className="py-[120px] max-md:py-[60px]">
      {/* Title — 48px, fade-up entrance */}
      <motion.h2
        className="font-semibold tracking-tight text-neutral-900 px-6 md:px-12 lg:px-24 mb-10"
        style={{ fontSize: "48px" }}
        initial={{ opacity: 0, y: 24 }}
        whileInView={{ opacity: 1, y: 0 }}
        viewport={{ once: true, margin: "-80px" }}
        transition={{ duration: 0.7, ease: [0.25, 0.1, 0.25, 1] }}
      >
        {title}
      </motion.h2>

      <motion.div
        initial={{ opacity: 0, y: 32 }}
        whileInView={{ opacity: 1, y: 0 }}
        viewport={{ once: true, margin: "-80px" }}
        transition={{ duration: 0.7, ease: [0.25, 0.1, 0.25, 1], delay: 0.1 }}
      >
        {/* Full-bleed image */}
        <div
          className="w-full aspect-[16/9] bg-neutral-100 overflow-hidden"
          style={{ borderRadius: "8px" }}
          role="img"
          aria-label={imageAlt}
        >
          <div className="w-full h-full flex items-center justify-center text-neutral-400 text-base select-none">
            {imageAlt}
          </div>
        </div>

        {/* Caption */}
        <p className="mt-6 text-base text-neutral-600 leading-relaxed px-6 md:px-12 lg:px-24">
          {caption}
        </p>
      </motion.div>
    </section>
  );
}
