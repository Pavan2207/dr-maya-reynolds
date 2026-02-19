"use client";

const testimonials = [
  {
    id: 1,
    name: "Sarah M.",
    type: "Individual Therapy",
    rating: 5,
    text: "Dr. Reynolds has been instrumental in my journey to better mental health. Her compassionate approach and practical strategies have helped me overcome anxiety and build stronger relationships. I finally feel like I'm living my best life.",
    image: "👩‍🦰",
  },
  {
    id: 2,
    name: "James & Lisa T.",
    type: "Couples Counseling",
    rating: 5,
    text: "We were struggling to communicate effectively before starting couples counseling with Dr. Reynolds. Through her guidance, we've learned to understand each other better and rebuild our connection. Our marriage has never been stronger.",
    image: "👨‍👩‍👦",
  },
  {
    id: 3,
    name: "Michael R.",
    type: "Individual Therapy",
    rating: 5,
    text: "After years of struggling with depression, I found Dr. Reynolds. Her evidence-based approach combined with genuine empathy created a safe space for me to heal. I've made more progress in 6 months than I have in years.",
    image: "👨",
  },
  {
    id: 4,
    name: "The Anderson Family",
    type: "Family Therapy",
    rating: 5,
    text: "Our family was going through a difficult time, and Dr. Reynolds helped us navigate through it with grace and expertise. She gave us tools to communicate better and strengthened our family bonds. We're forever grateful.",
    image: "👨‍👩‍👧‍👦",
  },
  {
    id: 5,
    name: "Emily K.",
    type: "Individual Therapy",
    rating: 5,
    text: "I was skeptical about therapy at first, but Dr. Reynolds made me feel comfortable from day one. She's patient, understanding, and incredibly knowledgeable. I've grown so much as a person thanks to our sessions.",
    image: "👩",
  },
  {
    id: 6,
    name: "David & Maria L.",
    type: "Couples Counseling",
    rating: 5,
    text: "We were on the brink of separation when we decided to try counseling. Dr. Reynolds helped us see each other's perspectives and gave us the tools to work through our issues. We're now happier than ever.",
    image: "👨‍👩",
  },
];

export default function Testimonials() {
  return (
    <section id="testimonials" className="py-20 bg-white">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        {/* Section Header */}
        <div className="text-center max-w-3xl mx-auto mb-16">
          <span className="text-primary-600 font-medium tracking-wide uppercase text-sm">
            Testimonials
          </span>
          <h2 className="text-3xl md:text-4xl font-serif font-semibold text-stone-800 mt-2">
            What My Clients Say
          </h2>
          <p className="text-stone-600 mt-4 text-lg">
            I am honored to have helped so many individuals, couples, and families 
            find healing and growth. Here are some testimonials from my clients.
          </p>
        </div>

        {/* Testimonials Grid */}
        <div className="grid md:grid-cols-2 lg:grid-cols-3 gap-8">
          {testimonials.map((testimonial) => (
            <div
              key={testimonial.id}
              className="bg-gradient-to-br from-stone-50 to-white rounded-2xl p-8 shadow-lg hover:shadow-xl transition-all duration-300 transform hover:-translate-y-2"
            >
              {/* Client Avatar */}
              <div className="flex items-center gap-4 mb-4">
                <div className="w-14 h-14 bg-gradient-to-br from-primary-400 to-accent-400 rounded-full flex items-center justify-center text-2xl">
                  {testimonial.image}
                </div>
                <div>
                  <h4 className="font-semibold text-stone-800">
                    {testimonial.name}
                  </h4>
                  <p className="text-sm text-primary-600">{testimonial.type}</p>
                </div>
              </div>

              {/* Star Rating */}
              <div className="flex gap-1 mb-4">
                {[...Array(testimonial.rating)].map((_, i) => (
                  <svg
                    key={i}
                    className="w-5 h-5 text-yellow-400"
                    fill="currentColor"
                    viewBox="0 0 20 20"
                  >
                    <path d="M9.049 2.927c.3-.921 1.603-.921 1.902 0l1.07 3.292a1 1 0 00.95.69h3.462c.969 0 1.371 1.24.588 1.81l-2.8 2.034a1 1 0 00-.364 1.118l1.07 3.292c.3.921-.755 1.688-1.54 1.118l-2.8-2.034a1 1 0 00-1.175 0l-2.8 2.034c-.784.57-1.838-.197-1.539-1.118l1.07-3.292a1 1 0 00-.364-1.118L2.98 8.72c-.783-.57-.38-1.81.588-1.81h3.461a1 1 0 00.951-.69l1.07-3.292z" />
                  </svg>
                ))}
              </div>

              {/* Testimonial Text */}
              <p className="text-stone-600 leading-relaxed italic">
                &ldquo;{testimonial.text}&rdquo;
              </p>
            </div>
          ))}
        </div>

        {/* Additional Trust Indicators */}
        <div className="mt-16 bg-gradient-to-r from-primary-50 to-accent-50 rounded-3xl p-8 md:p-12">
          <div className="grid md:grid-cols-3 gap-8 text-center">
            <div>
              <div className="text-4xl font-bold text-primary-600 mb-2">500+</div>
              <div className="text-stone-600">Clients Helped</div>
            </div>
            <div>
              <div className="text-4xl font-bold text-primary-600 mb-2">10+</div>
              <div className="text-stone-600">Years Experience</div>
            </div>
            <div>
              <div className="text-4xl font-bold text-primary-600 mb-2">98%</div>
              <div className="text-stone-600">Client Satisfaction</div>
            </div>
          </div>
        </div>

        {/* CTA */}
        <div className="text-center mt-12">
          <a
            href="#contact"
            className="inline-block bg-primary-600 text-white px-8 py-4 rounded-full hover:bg-primary-700 transition-colors font-medium"
          >
            Start Your Journey Today
          </a>
        </div>
      </div>
    </section>
  );
}
