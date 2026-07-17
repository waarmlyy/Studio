"use client";

import { motion } from "framer-motion";
import { CaseStudySection } from "@/components/CaseStudySection";
import { ContactForm } from "@/components/ContactForm";

const caseStudies = [
  {
    title: "Case Study 1",
    caption: "Brand identity for a local bakery.",
    imageAlt: "Case Study 1 — Brand identity for a local bakery",
  },
  {
    title: "Case Study 2",
    caption: "Visual system for a wellness startup.",
    imageAlt: "Case Study 2 — Visual system for a wellness startup",
  },
  {
    title: "Case Study 3",
    caption: "Packaging design for an artisan coffee roaster.",
    imageAlt: "Case Study 3 — Packaging design for an artisan coffee roaster",
  },
];

export default function Home() {
  return (
    <main className="w-full">
      {/* Hero */}
      <section className="py-[120px] max-md:py-[60px] px-6 md:px-12 lg:px-24">
        <motion.div
          initial={{ opacity: 0, y: 24 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.8, ease: [0.25, 0.1, 0.25, 1] }}
        >
          <h1
            className="font-semibold tracking-tight leading-tight text-neutral-900"
            style={{ fontSize: "48px" }}
          >
            Studio
          </h1>
          <p className="mt-4 text-base text-neutral-600">
            Branding that looks intentional.
          </p>
        </motion.div>
      </section>

      {/* Divider */}
      <div className="border-t border-neutral-100" />

      {/* Case Studies — no horizontal padding wrapper so images are full-bleed */}
      <div>
        {caseStudies.map((cs, i) => (
          <div key={i}>
            <CaseStudySection title={cs.title} caption={cs.caption} imageAlt={cs.imageAlt} />
            {i < caseStudies.length - 1 && (
              <div className="border-t border-neutral-100" />
            )}
          </div>
        ))}
      </div>

      {/* Divider */}
      <div className="border-t border-neutral-100" />

      {/* Studio Positioning */}
      <section className="py-[120px] max-md:py-[60px] px-6 md:px-12 lg:px-24">
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          whileInView={{ opacity: 1, y: 0 }}
          viewport={{ once: true, margin: "-80px" }}
          transition={{ duration: 0.6, ease: [0.25, 0.1, 0.25, 1] }}
        >
          <p className="text-base text-neutral-700 leading-relaxed max-w-prose">
            We are a three-person branding studio.{" "}
            We create identities that make small businesses look extraordinary.
          </p>
        </motion.div>
      </section>

      {/* Divider */}
      <div className="border-t border-neutral-100" />

      {/* Contact */}
      <section className="py-[120px] max-md:py-[60px] px-6 md:px-12 lg:px-24">
        <motion.h2
          className="font-semibold text-neutral-900 mb-10"
          style={{ fontSize: "48px" }}
          initial={{ opacity: 0, y: 20 }}
          whileInView={{ opacity: 1, y: 0 }}
          viewport={{ once: true, margin: "-80px" }}
          transition={{ duration: 0.6, ease: [0.25, 0.1, 0.25, 1] }}
        >
          Contact
        </motion.h2>
        <ContactForm />
      </section>
    </main>
  );
}
