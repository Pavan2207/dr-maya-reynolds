"use client";

import { useState } from "react";

export default function Navbar() {
  const [isOpen, setIsOpen] = useState(false);

  return (
    <nav className="fixed top-0 left-0 right-0 z-50 bg-white/95 backdrop-blur-sm border-b border-stone-100">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div className="flex justify-between items-center h-20">
          {/* Logo */}
          <div className="flex-shrink-0">
            <a href="/" className="text-2xl font-serif font-semibold text-primary-700">
              Dr. Maya Reynolds
            </a>
            <p className="text-xs text-secondary-500 tracking-wide">Licensed Therapist</p>
          </div>

          {/* Desktop Navigation */}
          <div className="hidden md:flex items-center space-x-8">
            <a href="#about" className="text-stone-600 hover:text-primary-600 transition-colors font-medium">
              About
            </a>
            <a href="#services" className="text-stone-600 hover:text-primary-600 transition-colors font-medium">
              Services
            </a>
            <a href="#testimonials" className="text-stone-600 hover:text-primary-600 transition-colors font-medium">
              Testimonials
            </a>
            <a href="#pricing" className="text-stone-600 hover:text-primary-600 transition-colors font-medium">
              Pricing
            </a>
            <a href="#office" className="text-stone-600 hover:text-primary-600 transition-colors font-medium">
              Our Office
            </a>
            <a
              href="#contact"
              className="bg-primary-600 text-white px-6 py-2.5 rounded-full hover:bg-primary-700 transition-colors font-medium"
            >
              Contact Me
            </a>
          </div>

          {/* Mobile menu button */}
          <div className="md:hidden">
            <button
              onClick={() => setIsOpen(!isOpen)}
              className="text-stone-600 hover:text-primary-600 p-2"
              aria-label="Toggle menu"
            >
              <svg
                className="w-6 h-6"
                fill="none"
                stroke="currentColor"
                viewBox="0 0 24 24"
              >
                {isOpen ? (
                  <path
                    strokeLinecap="round"
                    strokeLinejoin="round"
                    strokeWidth={2}
                    d="M6 18L18 6M6 6l12 12"
                  />
                ) : (
                  <path
                    strokeLinecap="round"
                    strokeLinejoin="round"
                    strokeWidth={2}
                    d="M4 6h16M4 12h16M4 18h16"
                  />
                )}
              </svg>
            </button>
          </div>
        </div>
      </div>

      {/* Mobile Navigation */}
      {isOpen && (
        <div className="md:hidden bg-white border-t border-stone-100">
          <div className="px-4 py-4 space-y-3">
            <a
              href="#about"
              className="block text-stone-600 hover:text-primary-600 transition-colors font-medium py-2"
              onClick={() => setIsOpen(false)}
            >
              About
            </a>
            <a
              href="#services"
              className="block text-stone-600 hover:text-primary-600 transition-colors font-medium py-2"
              onClick={() => setIsOpen(false)}
            >
              Services
            </a>
            <a
              href="#testimonials"
              className="block text-stone-600 hover:text-primary-600 transition-colors font-medium py-2"
              onClick={() => setIsOpen(false)}
            >
              Testimonials
            </a>
            <a
              href="#pricing"
              className="block text-stone-600 hover:text-primary-600 transition-colors font-medium py-2"
              onClick={() => setIsOpen(false)}
            >
              Pricing
            </a>
            <a
              href="#office"
              className="block text-stone-600 hover:text-primary-600 transition-colors font-medium py-2"
              onClick={() => setIsOpen(false)}
            >
              Our Office
            </a>
            <a
              href="#contact"
              className="block bg-primary-600 text-white px-6 py-3 rounded-full hover:bg-primary-700 transition-colors font-medium text-center"
              onClick={() => setIsOpen(false)}
            >
              Contact Me
            </a>
          </div>
        </div>
      )}
    </nav>
  );
}
