"use client";

const crisisResources = [
  {
    name: "National Suicide Prevention Lifeline",
    phone: "988",
    description: "24/7, free and confidential support for people in distress",
    availability: "24/7",
    icon: "📞",
    website: "988lifeline.org",
  },
  {
    name: "Crisis Text Line",
    phone: "Text HOME to 741741",
    description: "Text-based support for anyone in crisis",
    availability: "24/7",
    icon: "💬",
    website: "crisistextline.org",
  },
  {
    name: "SAMHSA National Helpline",
    phone: "1-800-662-4357",
    description: "Free, confidential, 24/7 treatment referral and information service",
    availability: "24/7",
    icon: "🏥",
    website: "samhsa.gov/find-help/national-helpline",
  },
  {
    name: "The Trevor Project",
    phone: "1-866-488-7386",
    description: "Crisis intervention and suicide prevention services to lesbian, gay, bisexual, transgender, queer & questioning (LGBTQ) young people",
    availability: "24/7",
    icon: "🌈",
    website: "thetrevorproject.org",
  },
  {
    name: "Veterans Crisis Line",
    phone: "988 (Press 1)",
    description: "Connect with the Veterans Crisis Line to reach caring, qualified responders with the Department of Veterans Affairs",
    availability: "24/7",
    icon: "🎖️",
    website: "veteranscrisisline.net",
  },
];

const localResources = [
  {
    name: "San Francisco General Hospital Psychiatric Emergency",
    phone: "(415) 206-8123",
    description: "24-hour psychiatric emergency services",
    address: "1001 Potrero Ave, San Francisco, CA 94110",
  },
  {
    name: "Crisis Stabilization Unit - San Francisco",
    phone: "(415) 255-2727",
    description: "Short-term residential program for adults in psychiatric crisis",
    address: "1131 Mission St, San Francisco, CA 94103",
  },
];

export default function CrisisResources() {
  return (
    <section className="py-20 bg-gradient-to-br from-red-50 to-stone-50">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        {/* Emergency Banner */}
        <div className="bg-red-600 text-white rounded-2xl p-6 md:p-8 mb-12 text-center">
          <div className="text-4xl mb-4">🆘</div>
          <h2 className="text-2xl md:text-3xl font-serif font-bold mb-4">
            In Crisis? You Are Not Alone
          </h2>
          <p className="text-lg text-red-100 max-w-2xl mx-auto mb-6">
            If you or someone you know is in immediate danger, please call 911 or go to your nearest emergency room immediately.
          </p>
          <div className="flex flex-col sm:flex-row gap-4 justify-center">
            <a
              href="tel:988"
              className="bg-white text-red-600 px-8 py-3 rounded-full font-bold hover:bg-red-50 transition-colors inline-flex items-center justify-center gap-2"
            >
              <span>📞</span> Call 988 Now
            </a>
            <a
              href="tel:911"
              className="border-2 border-white text-white px-8 py-3 rounded-full font-bold hover:bg-red-700 transition-colors inline-flex items-center justify-center gap-2"
            >
              <span>🚨</span> Call 911
            </a>
          </div>
        </div>

        {/* Section Header */}
        <div className="text-center max-w-3xl mx-auto mb-12">
          <span className="text-red-600 font-medium tracking-wide uppercase text-sm">
            Crisis Resources
          </span>
          <h2 className="text-3xl md:text-4xl font-serif font-semibold text-stone-800 mt-2">
            Help Is Available
          </h2>
          <p className="text-stone-600 mt-4 text-lg">
            If you&apos;re experiencing a mental health crisis, please reach out to these free, confidential resources available 24/7.
          </p>
        </div>

        {/* Crisis Hotlines Grid */}
        <div className="grid md:grid-cols-2 lg:grid-cols-3 gap-6 mb-12">
          {crisisResources.map((resource, index) => (
            <div
              key={index}
              className="bg-white rounded-2xl p-6 shadow-lg hover:shadow-xl transition-all duration-300 border-l-4 border-red-500"
            >
              <div className="flex items-start gap-4">
                <div className="text-3xl">{resource.icon}</div>
                <div className="flex-1">
                  <h3 className="text-lg font-semibold text-stone-800 mb-1">
                    {resource.name}
                  </h3>
                  <p className="text-red-600 font-bold text-lg mb-2">
                    {resource.phone}
                  </p>
                  <p className="text-stone-600 text-sm mb-3">
                    {resource.description}
                  </p>
                  <div className="flex items-center gap-2 text-sm text-green-600 font-medium">
                    <span className="w-2 h-2 bg-green-500 rounded-full animate-pulse"></span>
                    {resource.availability}
                  </div>
                </div>
              </div>
            </div>
          ))}
        </div>

        {/* Local Resources */}
        <div className="bg-white rounded-2xl p-8 shadow-lg mb-12">
          <h3 className="text-xl font-semibold text-stone-800 mb-6 flex items-center gap-2">
            <span>📍</span> Local San Francisco Resources
          </h3>
          <div className="grid md:grid-cols-2 gap-6">
            {localResources.map((resource, index) => (
              <div
                key={index}
                className="bg-stone-50 rounded-xl p-5"
              >
                <h4 className="font-semibold text-stone-800 mb-2">
                  {resource.name}
                </h4>
                <p className="text-primary-600 font-medium mb-1">
                  📞 {resource.phone}
                </p>
                <p className="text-stone-600 text-sm mb-2">
                  {resource.description}
                </p>
                <p className="text-stone-500 text-sm">
                  📍 {resource.address}
                </p>
              </div>
            ))}
          </div>
        </div>

        {/* Additional Support Message */}
        <div className="bg-gradient-to-r from-primary-50 to-accent-50 rounded-2xl p-8 text-center">
          <div className="text-4xl mb-4">💚</div>
          <h3 className="text-xl font-semibold text-stone-800 mb-2">
            Remember: Seeking Help is a Sign of Strength
          </h3>
          <p className="text-stone-600 max-w-2xl mx-auto mb-4">
            You don&apos;t have to face these challenges alone. Reaching out for support is one of the most 
            courageous things you can do. If you&apos;re not in immediate crisis but need someone to talk to, 
            please don&apos;t hesitate to contact me for a consultation.
          </p>
          <a
            href="#contact"
            className="inline-block bg-primary-600 text-white px-8 py-3 rounded-full hover:bg-primary-700 transition-colors font-medium"
          >
            Get in Touch
          </a>
        </div>

        {/* Disclaimer */}
        <p className="text-center text-stone-500 text-sm mt-8">
          Disclaimer: This information is provided for educational purposes only. If you are experiencing a medical emergency, 
          please call 911 or go to your nearest emergency room immediately.
        </p>
      </div>
    </section>
  );
}
