const apiServerUrl = process.env.API_SERVER_URL;

/** @type {import('next').NextConfig} */
const nextConfig = {
  async rewrites() {
    if (!apiServerUrl) return [];

    return [
      {
        source: '/api/:path*',
        destination: `${apiServerUrl}/api/:path*`,
      },
    ];
  },
};

module.exports = nextConfig;
