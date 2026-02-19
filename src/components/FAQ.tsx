"use client";

import { useState } from "react";

const faqs = [
  {
    question: "What can I expect in our first session?",
    answer: "Our first session will be an opportunity for us to get to know each other. I'll ask you about your reasons for seeking therapy, your background, and what you hope to achieve. This helps me understand your unique situation and develop a personalized treatment plan. Feel free to ask any questions you have about the therapy process.",
  },
  {
    question: "How long are therapy sessions?",
    answer: "Standard therapy sessions are 50 minutes long. Extended sessions (80 minutes) are available for couples counseling or when deeper work is needed. We'll discuss session length during our initial consultation based on your needs.",
  },
  {
    question: "How often will we meet?",
    answer: "Frequency depends on your specific needs. Many clients begin with weekly sessions and then transition to bi-weekly or monthly maintenance sessions as they make progress. We'll work together to determine the best schedule for you.",
  },
  {
    question: "Is everything I share confidential?",
    answer: "Absolutely. Everything you share in therapy is strictly confidential. I adhere to strict ethical guidelines and HIPAA regulations to protect your privacy. There are only a few rare exceptions where confidentiality must be broken, which I'll explain in detail during our first session.",
  },
  {
    question: "Do you accept insurance?",
    answer: "I accept most major insurance plans and can provide you with the necessary documentation to file for out-of-network benefits. I also offer a sliding scale fee for those without insurance coverage. Let's discuss payment options during our initial consultation.",
  },
  {
    question: "How long does therapy take?",
    answer: "The duration of therapy varies greatly depending on your specific concerns and goals. Some clients find relief in just a few sessions, while others benefit from longer-term therapy. We'll regularly review your progress and discuss when it might be appropriate to end treatment.",
  },
];

export default function FAQ() {
  const [openIndex, setOpenIndex] = useState<number | null>(0);

  return (
    <section id="faq" className="py-20 bg-white">
      <div className="max-w-3xl mx-auto px-4 sm:px-6 lg:px-8">
        <div className="text-center mb-16">
          <span className="text-primary-600 font-medium tracking-wide uppercase text-sm">
            Common Questions
          </span>
          <h2 className="text-3xl md:text-4xl font-serif font-semibold text-stone-800 mt-2">
            Frequently Asked Questions
          </h2>
          <p className="text-stone-600 mt-4 text-lg">
            Find answers to common questions about therapy and my practice.
          </p>
        </div>

        <div className="space-y-4">
          {faqs.map((faq, index) => (
            <div
              key={index}
              className="border border-stone-200 rounded-lg overflow-hidden"
            >
              <button
                onClick={() => setOpenIndex(openIndex === index ? null : index)}
                className="w-full px-6 py-4 text-left flex justify-between items-center bg-stone-50 hover:bg-stone-100 transition-colors"
              >
                <span className="font-medium text-stone-800">{faq.question}</span>
                <svg
                  className={`w-5 h-5 text-primary-600 transition-transform ${
                    openIndex === index ? "rotate-180" : ""
                  }`}
                  fill="none"
                  stroke="currentColor"
                  viewBox="0 0 24 24"
                >
                  <path
                    strokeLinecap="round"
                    strokeLinejoin="round"
                    strokeWidth={2}
                    d="M19 9l-7 7-7-7"
                  />
                </svg>
              </button>
              {openIndex === index && (
                <div className="px-6 py-4 bg-white">
                  <p className="text-stone-600 leading-relaxed">{faq.answer}</p>
                </div>
              )}
            </div>
          ))}
        </div>

        <div className="text-center mt-12">
          <p className="text-stone-600 mb-4">
            Still have questions? I'd be happy to discuss them with you.
          </p>
          <a
            href="#contact"
            className="inline-block bg-primary-600 text-white px-8 py-3 rounded-full hover:bg-primary-700 transition-colors font-medium"
          >
            Get in Touch
          </a>
        </div>
      </div>
    </section>
  );
}
