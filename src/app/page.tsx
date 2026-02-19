import Navbar from "@/components/Navbar";
import Hero from "@/components/Hero";
import About from "@/components/About";
import Services from "@/components/Services";
import Testimonials from "@/components/Testimonials";
import Pricing from "@/components/Pricing";
import OurOffice from "@/components/OurOffice";
import ContactForm from "@/components/ContactForm";
import CrisisResources from "@/components/CrisisResources";
import FAQ from "@/components/FAQ";
import Footer from "@/components/Footer";

export default function Home() {
  return (
    <main className="min-h-screen">
      <Navbar />
      <Hero />
      <About />
      <Services />
      <Testimonials />
      <Pricing />
      <OurOffice />
      <ContactForm />
      <CrisisResources />
      <FAQ />
      <Footer />
    </main>
  );
}
