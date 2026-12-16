import type { Metadata } from "next";
import "./globals.css";

export const metadata: Metadata = {
  title: "Jafer AI Studio — Create videos with AI",
  description: "Turn your ideas into cinematic video storyboards with Jafer AI Studio.",
};

export default function RootLayout({ children }: Readonly<{ children: React.ReactNode }>) {
  return (
    <html lang="en">
      <body>{children}</body>
    </html>
  );
}
