"use client";

import Image from "next/image";

export default function OurOffice() {
  return (
    <section id="office" className="py-20 bg-stone-50">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        {/* Section Header */}
        <div className="text-center max-w-3xl mx-auto mb-16">
          <span className="text-primary-600 font-medium tracking-wide uppercase text-sm">
            Our Office
          </span>
          <h2 className="text-3xl md:text-4xl font-serif font-semibold text-stone-800 mt-2">
            A Warm and Welcoming Space
          </h2>
          <p className="text-stone-600 mt-4 text-lg">
            Our office is designed to provide a comfortable, safe, and private 
            environment for your therapy sessions.
          </p>
        </div>

        {/* Office Images Grid - Improved styling */}
        <div className="grid md:grid-cols-2 gap-8 mb-12">
          {/* Waiting Room Image */}
          <div className="relative group">
            <div className="relative aspect-[4/3] rounded-2xl overflow-hidden shadow-lg">
              <Image
                src="/office1.jpeg"
                alt="Waiting Room - Comfortable and welcoming space"
                fill
                className="object-cover group-hover:scale-105 transition-transform duration-500"
              />
              {/* Overlay */}
              <div className="absolute inset-0 bg-gradient-to-t from-black/50 to-transparent opacity-0 group-hover:opacity-100 transition-opacity duration-300"></div>
              {/* Label */}
              <div className="absolute bottom-4 left-4 text-white opacity-0 group-hover:opacity-100 transition-opacity duration-300">
                <p className="font-semibold text-lg">Waiting Room</p>
                <p className="text-sm opacity-90">Comfortable and welcoming space</p>
              </div>
            </div>
          </div>
          
          {/* Therapy Room Image */}
          <div className="relative group">
            <div className="relative aspect-[4/3] rounded-2xl overflow-hidden shadow-lg">
              <Image
                src="/office2.jpeg"
                alt="Therapy Room - Private and peaceful space"
                fill
                className="object-cover group-hover:scale-105 transition-transform duration-500"
              />
              {/* Overlay */}
              <div className="absolute inset-0 bg-gradient-to-t from-black/50 to-transparent opacity-0 group-hover:opacity-100 transition-opacity duration-300"></div>
              {/* Label */}
              <div className="absolute bottom-4 left-4 text-white opacity-0 group-hover:opacity-100 transition-opacity duration-300">
                <p className="font-semibold text-lg">Therapy Room</p>
                <p className="text-sm opacity-90">Private and peaceful space</p>
              </div>
            </div>
          </div>
        </div>

        {/* Office Features */}
        <div className="grid md:grid-cols-4 gap-6">
          <div className="bg-white p-6 rounded-xl shadow-md text-center hover:shadow-lg transition-shadow">
            <div className="text-3xl mb-3">🌿</div>
            <h4 className="font-semibold text-stone-800 mb-2">Natural Light</h4>
            <p className="text-stone-600 text-sm">
              Bright, sunny spaces that promote healing and positivity
            </p>
          </div>
          <div className="bg-white p-6 rounded-xl shadow-md text-center hover:shadow-lg transition-shadow">
            <div className="text-3xl mb-3">🔒</div>
            <h4 className="font-semibold text-stone-800 mb-2">Private & Secure</h4>
            <p className="text-stone-600 text-sm">
              Soundproof rooms ensuring complete confidentiality
            </p>
          </div>
          <div className="bg-white p-6 rounded-xl shadow-md text-center hover:shadow-lg transition-shadow">
            <div className="text-3xl mb-3">🪑</div>
            <h4 className="font-semibold text-stone-800 mb-2">Comfortable Seating</h4>
            <p className="text-stone-600 text-sm">
              Cozy, ergonomic furniture for your comfort
            </p>
          </div>
          <div className="bg-white p-6 rounded-xl shadow-md text-center hover:shadow-lg transition-shadow">
            <div className="text-3xl mb-3">🅿️</div>
            <h4 className="font-semibold text-stone-800 mb-2">Free Parking</h4>
            <p className="text-stone-600 text-sm">
              Convenient parking available for all clients
            </p>
          </div>
        </div>

        {/* Location Info */}
        <div className="mt-12 bg-white rounded-2xl p-8 shadow-lg">
          <div className="grid md:grid-cols-2 gap-8 items-center">
            <div>
              <h3 className="text-xl font-semibold text-stone-800 mb-4">
                Visit Us
              </h3>
              <div className="space-y-3 text-stone-600">
                <p className="flex items-start">
                  <span className="text-primary-600 mr-3">📍</span>
                  <span>123 Healing Lane, Suite 200<br />San Francisco, CA 94102</span>
                </p>
                <p className="flex items-center">
                  <span className="text-primary-600 mr-3">📞</span>
                  <span>(555) 123-4567</span>
                </p>
                <p className="flex items-center">
                  <span className="text-primary-600 mr-3">✉️</span>
                  <span>dr.reynolds@example.com</span>
                </p>
                <p className="flex items-center">
                  <span className="text-primary-600 mr-3">🕐</span>
                  <span>Mon-Fri: 9am - 6pm<br />Sat: By appointment</span>
                </p>
              </div>
            </div>
            <div className="bg-stone-100 rounded-xl h-64 flex items-center justify-center">
              <p className="text-stone-500">Map placeholder</p>
            </div>
          </div>
        </div>
      </div>
    </section>
  );
}
