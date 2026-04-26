import "./globals.css";
import type { Metadata } from "next";

export const metadata: Metadata = {
  title: "Skills Polarization — Atalay 2018 extended",
  description: "Replication of Atalay et al. (2018) task-share trends, with a UAE comparative layer.",
};

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="en">
      <body>{children}</body>
    </html>
  );
}
