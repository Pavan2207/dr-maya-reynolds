"use client";

import Image from "next/image";

export default function Hero() {
  return (
    <section className="relative min-h-screen flex items-center justify-center pt-20 overflow-hidden bg-gradient-to-br from-stone-50 via-white to-primary-50">
      {/* Background decorative elements */}
      <div className="absolute top-20 left-10 w-64 h-64 bg-primary-100 rounded-full blur-3xl opacity-50"></div>
      <div className="absolute bottom-20 right-10 w-96 h-96 bg-accent-100 rounded-full blur-3xl opacity-50"></div>
      <div className="absolute top-1/2 left-1/2 -translate-x-1/2 -translate-y-1/2 w-[600px] h-[600px] bg-gradient-to-r from-primary-50 to-accent-50 rounded-full blur-3xl opacity-30"></div>
      
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-16 md:py-24 relative z-10">
        <div className="grid md:grid-cols-2 gap-12 lg:gap-16 items-center">
          {/* Left Content */}
          <div className="space-y-8 order-2 md:order-1">
            <div className="inline-block animate-fade-in">
              <span className="bg-primary-100 text-primary-700 px-5 py-2 rounded-full text-sm font-semibold shadow-md">
                Licensed Marriage & Family Therapist
              </span>
            </div>
            
            <h1 className="text-5xl md:text-6xl lg:text-7xl font-serif font-bold text-stone-800 leading-tight animate-slide-up">
              Finding Your{' '}
              <span className="text-transparent bg-clip-text bg-gradient-to-r from-primary-500 to-accent-500">
                Path to Healing
              </span>
              {' '} & Growth
            </h1>
            
            <p className="text-xl text-stone-600 leading-relaxed max-w-lg animate-slide-up" style={{ animationDelay: '0.1s' }}>
              I help individuals, couples, and families navigate life&apos;s challenges 
              with compassion and evidence-based techniques. Together, we can 
              unlock your potential for a more fulfilling life.
            </p>
            
            <div className="flex flex-col sm:flex-row gap-4 animate-slide-up" style={{ animationDelay: '0.2s' }}>
              <a
                href="#contact"
                className="bg-gradient-to-r from-primary-500 to-primary-600 text-white px-10 py-4 rounded-full hover:from-primary-600 hover:to-primary-700 transition-all duration-300 font-semibold text-center shadow-lg hover:shadow-xl transform hover:-translate-y-2"
              >
                Schedule a Consultation
              </a>
              <a
                href="#services"
                className="border-2 border-primary-500 text-primary-600 px-10 py-4 rounded-full hover:bg-primary-50 transition-all duration-300 font-semibold text-center"
              >
                Learn About Services
              </a>
            </div>
            
            {/* Trust Indicators */}
            <div className="pt-6 flex items-center gap-8 text-sm text-stone-500 animate-fade-in" style={{ animationDelay: '0.3s' }}>
              <div className="flex items-center gap-2 bg-white/60 px-4 py-2 rounded-full shadow-sm">
                <svg className="w-5 h-5 text-primary-500" fill="currentColor" viewBox="0 0 20 20">
                  <path fillRule="evenodd" d="M10 18a8 8 0 100-16 8 8 0 000 16zm3.707-9.293a1 1 0 00-1.414-1.414L9 10.586 7.707 9.293a1 1 0 00-1.414 1.414l2 2a1 1 0 001.414 0l4-4z" clipRule="evenodd" />
                </svg>
                <span className="font-medium">Licensed & Insured</span>
              </div>
              <div className="flex items-center gap-2 bg-white/60 px-4 py-2 rounded-full shadow-sm">
                <svg className="w-5 h-5 text-primary-500" fill="currentColor" viewBox="0 0 20 20">
                  <path fillRule="evenodd" d="M10 18a8 8 0 100-16 8 8 0 000 16zm3.707-9.293a1 1 0 00-1.414-1.414L9 10.586 7.707 9.293a1 1 0 00-1.414 1.414l2 2a1 1 0 001.414 0l4-4z" clipRule="evenodd" />
                </svg>
                <span className="font-medium">10+ Years Experience</span>
              </div>
            </div>
          </div>
          
          {/* Right Image - Enhanced styling */}
          <div className="relative order-1 md:order-2">
            <div className="relative max-w-md mx-auto md:max-w-none">
              {/* Multiple decorative layers */}
              <div className="absolute -inset-6 bg-gradient-to-br from-primary-200 via-primary-100 to-accent-200 rounded-3xl transform rotate-6"></div>
              <div className="absolute -inset-3 bg-gradient-to-tr from-accent-100 to-primary-100 rounded-3xl transform -rotate-3"></div>
              
              {/* Actual image container */}
              <div className="relative rounded-3xl overflow-hidden shadow-2xl ring-4 ring-white/50">
                <Image
                  src="/dr-maya-reynolds.png"
                  alt="Dr. Maya Reynolds - Licensed Marriage & Family Therapist"
                  width={500}
                  height={600}
                  className="w-full h-auto object-contain"
                  priority
                  style={{ objectFit: 'contain' }}
                />
              </div>
              
              {/* Floating badges */}
              <div className="absolute -bottom-5 -right-5 bg-white rounded-2xl shadow-2xl px-8 py-4 animate-bounce" style={{ animationDuration: '3s' }}>
                <p className="text-lg font-bold text-stone-800">Dr. Maya Reynolds</p>
                <p className="text-sm text-primary-600 font-medium">LMFT #12345</p>
              </div>
              
              {/* Additional floating element */}
              <div className="absolute -top-5 -left-5 bg-gradient-to-r from-primary-500 to-accent-500 rounded-2xl shadow-xl px-6 py-3">
                <p className="text-white font-semibold">🩺 Expert Care</p>
              </div>
            </div>
            
            {/* Decorative elements */}
            <div className="absolute -bottom-10 -left-10 w-32 h-32 bg-accent-200 rounded-full opacity-40 animate-pulse"></div>
            <div className="absolute -top-10 -right-10 w-24 h-24 bg-primary-200 rounded-full opacity-40 animate-pulse" style={{ animationDelay: '1s' }}></div>
            
            {/* Stars decoration */}
            <div className="absolute top-1/4 -right-8 text-3xl">⭐</div>
            <div className="absolute bottom-1/4 -left-6 text-2xl">💚</div>
          </div>
        </div>
      </div>
    </section>
  );
}
