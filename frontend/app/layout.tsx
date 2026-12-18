'use client';

import './globals.css';
import { ToastProvider } from './components/ToastContext';
import { ToastContainer } from './components/ToastContainer';

export default function RootLayout({
  children,
}: {
  children: React.ReactNode
}) {
  return (
    <html lang="en">
      <head>
        <link rel="icon" href="/favicon.ico" sizes="any" />
        <link rel="icon" type="image/png" sizes="32x32" href="/cgi-causeway-logo-icon.png" />
        <link rel="icon" type="image/png" sizes="16x16" href="/cgi-causeway-logo-icon.png" />
        <link rel="shortcut icon" href="/cgi-causeway-logo-icon.png" />
        <link rel="apple-touch-icon" href="/cgi-causeway-logo-icon.png" />
      </head>
      <body>
        <ToastProvider>
          {children}
          <ToastContainer />
        </ToastProvider>
      </body>
    </html>
  );
}
