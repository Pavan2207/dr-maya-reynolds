"use client";

import Image from "next/image";

export default function About() {
  return (
    <section id="about" className="py-20 bg-white">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div className="grid md:grid-cols-2 gap-12 lg:gap-16 items-center">
          {/* Image Section - Improved styling */}
          <div className="relative order-2 md:order-1">
            <div className="relative max-w-lg mx-auto">
              {/* Decorative frame behind */}
              <div className="absolute -inset-4 bg-gradient-to-br from-primary-200 via-primary-100 to-accent-200 rounded-3xl transform -rotate-3"></div>
              
              {/* Actual image container */}
              <div className="relative rounded-2xl overflow-hidden shadow-xl">
                <Image
                  src="/dr-maya-reynolds.png"
                  alt="Dr. Maya Reynolds - Licensed Marriage & Family Therapist"
                  width={600}
                  height={600}
                  className="w-full h-auto object-contain"
                  style={{ objectFit: 'contain' }}
                />
              </div>
              
              {/* Floating badge */}
              <div className="absolute -bottom-5 -left-5 bg-white rounded-xl shadow-xl px-6 py-4">
                <p className="text-lg font-semibold text-stone-800">10+ Years</p>
                <p className="text-sm text-primary-600">Experience</p>
              </div>
            </div>
            
            {/* Decorative elements */}
            <div className="absolute -bottom-10 -left-10 w-32 h-32 bg-accent-100 rounded-full opacity-50"></div>
            <div className="absolute -top-10 -right-10 w-20 h-20 bg-primary-100 rounded-full opacity-50"></div>
          </div>

          {/* Content Section */}
          <div className="space-y-6 order-1 md:order-2">
            <span className="text-primary-600 font-medium tracking-wide uppercase text-sm">
              About Me
            </span>
            <h2 className="text-3xl md:text-4xl font-serif font-semibold text-stone-800">
              Compassionate Care for Your Mental Health Journey
            </h2>
            <div className="space-y-4 text-stone-600 leading-relaxed">
              <p>
                Hello, I&apos;m Dr. Maya Reynolds, a licensed Marriage and Family Therapist 
                dedicated to helping individuals, couples, and families find healing 
                and growth through evidence-based therapeutic approaches.
              </p>
              <p>
                With over 10 years of experience in the field, I specialize in 
                anxiety, depression, relationship challenges, family dynamics, and 
                personal growth. My approach combines warmth, empathy, and practical 
                strategies to help you navigate life&apos;s difficulties.
              </p>
              <p>
                I believe that everyone has the capacity for positive change, and my 
                role is to provide a safe, non-judgmental space where you can explore 
                your thoughts and feelings. Together, we&apos;ll work on developing coping 
                skills and strategies tailored to your unique situation.
              </p>
            </div>

            {/* Credentials */}
            <div className="grid grid-cols-2 gap-4 pt-4">
              <div className="bg-stone-50 p-4 rounded-lg hover:shadow-md transition-shadow">
                <h4 className="font-semibold text-stone-800">Education</h4>
                <p className="text-stone-600 text-sm">Ph.D. Clinical Psychology</p>
                <p className="text-stone-500 text-sm">Stanford University</p>
              </div>
              <div className="bg-stone-50 p-4 rounded-lg hover:shadow-md transition-shadow">
                <h4 className="font-semibold text-stone-800">Certifications</h4>
                <p className="text-stone-600 text-sm">LMFT #12345</p>
                <p className="text-stone-500 text-sm">AAMFT Member</p>
              </div>
            </div>
          </div>
        </div>
      </div>
    </section>
  );
}
