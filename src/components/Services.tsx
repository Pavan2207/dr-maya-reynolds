"use client";

const services = [
  {
    icon: "🧠",
    title: "Individual Therapy",
    description: "One-on-one sessions tailored to your unique needs. We work together to address anxiety, depression, stress, and personal growth challenges using evidence-based techniques.",
    features: ["Cognitive Behavioral Therapy", "Mindfulness-Based Therapy", "Stress Management"],
  },
  {
    icon: "💑",
    title: "Couples Counseling",
    description: "Strengthen your relationship through improved communication and deeper understanding. We help couples rebuild trust, enhance intimacy, and navigate relationship challenges.",
    features: ["Gottman Method", "Emotionally Focused Therapy", "Pre-Marital Counseling"],
  },
  {
    icon: "👨‍👩‍👧",
    title: "Family Therapy",
    description: "Help your family system function more harmoniously. We work with families to improve communication, resolve conflicts, and strengthen family bonds.",
    features: ["Family Systems Therapy", "Parent Coaching", "Structural Family Therapy"],
  },
];

export default function Services() {
  return (
    <section id="services" className="py-20 bg-stone-50">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        {/* Section Header */}
        <div className="text-center max-w-3xl mx-auto mb-16">
          <span className="text-primary-600 font-medium tracking-wide uppercase text-sm">
            Services I Offer
          </span>
          <h2 className="text-3xl md:text-4xl font-serif font-semibold text-stone-800 mt-2">
            Comprehensive Mental Health Support
          </h2>
          <p className="text-stone-600 mt-4 text-lg">
            I provide a range of therapeutic services designed to meet your specific needs 
            and help you achieve lasting positive change.
          </p>
        </div>

        {/* Services Grid */}
        <div className="grid md:grid-cols-3 gap-8">
          {services.map((service, index) => (
            <div
              key={index}
              className="bg-white rounded-2xl p-8 shadow-lg hover:shadow-xl transition-shadow duration-300"
            >
              <div className="text-4xl mb-4">{service.icon}</div>
              <h3 className="text-xl font-semibold text-stone-800 mb-3">
                {service.title}
              </h3>
              <p className="text-stone-600 mb-6 leading-relaxed">
                {service.description}
              </p>
              <ul className="space-y-2">
                {service.features.map((feature, idx) => (
                  <li key={idx} className="flex items-center text-stone-500 text-sm">
                    <svg
                      className="w-4 h-4 text-primary-600 mr-2"
                      fill="currentColor"
                      viewBox="0 0 20 20"
                    >
                      <path
                        fillRule="evenodd"
                        d="M16.707 5.293a1 1 0 010 1.414l-8 8a1 1 0 01-1.414 0l-4-4a1 1 0 011.414-1.414L8 12.586l7.293-7.293a1 1 0 011.414 0z"
                        clipRule="evenodd"
                      />
                    </svg>
                    {feature}
                  </li>
                ))}
              </ul>
            </div>
          ))}
        </div>

        {/* CTA */}
        <div className="text-center mt-12">
          <a
            href="#contact"
            className="inline-block bg-primary-600 text-white px-8 py-4 rounded-full hover:bg-primary-700 transition-colors font-medium"
          >
            Schedule a Consultation
          </a>
        </div>
      </div>
    </section>
  );
}
