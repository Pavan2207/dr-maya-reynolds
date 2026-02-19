"use client";

const pricingPlans = [
  {
    title: "Individual Session",
    price: "$150",
    duration: "50 min",
    description: "One-on-one therapy session tailored to your needs",
    features: [
      "Personalized treatment plan",
      "Evidence-based techniques",
      "Flexible scheduling",
      "Confidential sessions",
    ],
    popular: false,
  },
  {
    title: "Extended Session",
    price: "$220",
    duration: "80 min",
    description: "Deeper work for complex issues",
    features: [
      "Extended time for processing",
      "Comprehensive assessment",
      "Detailed homework resources",
      "Priority scheduling",
    ],
    popular: true,
  },
  {
    title: "Couples Counseling",
    price: "$200",
    duration: "60 min",
    description: "Strengthen your relationship together",
    features: [
      "Both partners included",
      "Communication tools",
      "Relationship assessment",
      "Actionable strategies",
    ],
    popular: false,
  },
];

const insuranceAccepted = [
  { name: "Blue Cross Blue Shield", icon: "🏥" },
  { name: "Aetna", icon: "🏥" },
  { name: "United Healthcare", icon: "🏥" },
  { name: "Cigna", icon: "🏥" },
  { name: "Kaiser Permanente", icon: "🏥" },
  { name: "Humana", icon: "🏥" },
];

const paymentOptions = [
  { name: "Credit/Debit Cards", icon: "💳" },
  { name: "HSA/FSA Cards", icon: "💳" },
  { name: "PayPal", icon: "💰" },
  { name: "Venmo", icon: "📱" },
  { name: "Cash", icon: "💵" },
  { name: "Check", icon: "📝" },
];

export default function Pricing() {
  return (
    <section id="pricing" className="py-20 bg-stone-50">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        {/* Section Header */}
        <div className="text-center max-w-3xl mx-auto mb-16">
          <span className="text-primary-600 font-medium tracking-wide uppercase text-sm">
            Pricing & Insurance
          </span>
          <h2 className="text-3xl md:text-4xl font-serif font-semibold text-stone-800 mt-2">
            Transparent Pricing for Quality Care
          </h2>
          <p className="text-stone-600 mt-4 text-lg">
            I offer competitive rates and accept a variety of insurance plans. 
            Let&apos;s find a payment option that works for you.
          </p>
        </div>

        {/* Pricing Cards */}
        <div className="grid md:grid-cols-3 gap-8 mb-16">
          {pricingPlans.map((plan, index) => (
            <div
              key={index}
              className={`bg-white rounded-3xl p-8 shadow-lg transition-all duration-300 ${
                plan.popular
                  ? "ring-4 ring-primary-500 transform scale-105"
                  : "hover:shadow-xl hover:-translate-y-2"
              }`}
            >
              {plan.popular && (
                <div className="bg-gradient-to-r from-primary-500 to-accent-500 text-white text-center py-2 px-4 rounded-full text-sm font-semibold mb-6 -mt-12">
                  Most Popular
                </div>
              )}
              <h3 className="text-xl font-semibold text-stone-800 mb-2">
                {plan.title}
              </h3>
              <div className="flex items-baseline mb-2">
                <span className="text-4xl font-bold text-primary-600">
                  {plan.price}
                </span>
                <span className="text-stone-500 ml-2">/ {plan.duration}</span>
              </div>
              <p className="text-stone-600 mb-6">{plan.description}</p>
              <ul className="space-y-3 mb-8">
                {plan.features.map((feature, idx) => (
                  <li key={idx} className="flex items-center text-stone-600">
                    <svg
                      className="w-5 h-5 text-primary-500 mr-3"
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
              <a
                href="#contact"
                className={`block text-center py-3 rounded-lg font-medium transition-colors ${
                  plan.popular
                    ? "bg-gradient-to-r from-primary-500 to-primary-600 text-white hover:from-primary-600 hover:to-primary-700"
                    : "bg-primary-50 text-primary-600 hover:bg-primary-100"
                }`}
              >
                Book Now
              </a>
            </div>
          ))}
        </div>

        {/* Insurance Accepted */}
        <div className="mb-16">
          <div className="text-center mb-8">
            <h3 className="text-2xl font-serif font-semibold text-stone-800 mb-2">
              Insurance Accepted
            </h3>
            <p className="text-stone-600">
              I accept most major insurance plans. Contact us to verify your coverage.
            </p>
          </div>
          <div className="grid grid-cols-2 md:grid-cols-3 lg:grid-cols-6 gap-4">
            {insuranceAccepted.map((insurance, index) => (
              <div
                key={index}
                className="bg-white rounded-xl p-4 shadow-md flex items-center justify-center gap-2 hover:shadow-lg transition-shadow"
              >
                <span className="text-2xl">{insurance.icon}</span>
                <span className="text-sm font-medium text-stone-700 text-center">
                  {insurance.name}
                </span>
              </div>
            ))}
          </div>
          <p className="text-center text-stone-500 text-sm mt-4">
            * Out-of-network benefits may also apply. Sliding scale available for qualifying clients.
          </p>
        </div>

        {/* Payment Options */}
        <div>
          <div className="text-center mb-8">
            <h3 className="text-2xl font-serif font-semibold text-stone-800 mb-2">
              Payment Options
            </h3>
            <p className="text-stone-600">
              Flexible payment methods for your convenience
            </p>
          </div>
          <div className="grid grid-cols-2 md:grid-cols-3 lg:grid-cols-5 gap-4">
            {paymentOptions.map((option, index) => (
              <div
                key={index}
                className="bg-white rounded-xl p-4 shadow-md flex items-center justify-center gap-2 hover:shadow-lg transition-shadow"
              >
                <span className="text-2xl">{option.icon}</span>
                <span className="text-sm font-medium text-stone-700">
                  {option.name}
                </span>
              </div>
            ))}
          </div>
        </div>

        {/* Sliding Scale Notice */}
        <div className="mt-12 bg-gradient-to-r from-primary-50 to-accent-50 rounded-2xl p-8 text-center">
          <h4 className="text-xl font-semibold text-stone-800 mb-2">
            Sliding Scale Options Available
          </h4>
          <p className="text-stone-600 max-w-2xl mx-auto">
            I believe quality mental health care should be accessible to everyone. 
            I offer a limited number of sliding scale slots for clients who demonstrate 
            financial need. Please inquire during your initial consultation.
          </p>
        </div>
      </div>
    </section>
  );
}
