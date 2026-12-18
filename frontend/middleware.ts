import { NextResponse } from 'next/server';
import type { NextRequest } from 'next/server';

export function middleware(req: NextRequest) {
  const basicAuth = req.headers.get('authorization');

  if (basicAuth) {
    const authValue = basicAuth.split(' ')[1];
    try {
      const [user, pwd] = atob(authValue).split(':');
      const validUser = process.env.BASIC_AUTH_USER || 'causeway';
      const validPass = process.env.BASIC_AUTH_PASSWORD || 'causeway_secret';

      if (user === validUser && pwd === validPass) {
        return NextResponse.next();
      }
    } catch {
      // Invalid base64 encoding
    }
  }

  return new NextResponse('Authentication Required', {
    status: 401,
    headers: {
      'WWW-Authenticate': 'Basic realm="Causeway Intelligence Workspace"',
    },
  });
}

export const config = {
  matcher: ['/((?!_next/static|_next/image|favicon\\.ico|.*\\.(?:svg|png|jpg|jpeg|gif|webp|ico)$).*)'],
};
