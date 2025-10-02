#!/usr/bin/env python3
"""
OSINT Tool - Open Source Intelligence Gathering
Author: Rahit Biswas
Version: 1.0.0
License: MIT

⚠️  WARNING: THIS TOOL IS FOR EDUCATIONAL PURPOSES ONLY
   Use only with proper authorization and in compliance with all applicable laws.
"""

import requests
import argparse
import json
import sys
import time
from datetime import datetime
from typing import Dict, List, Optional
import re

# Platform definitions with URLs
PLATFORMS = {
    "GitHub": "https://github.com/{}",
    "Twitter": "https://twitter.com/{}",
    "LinkedIn": "https://linkedin.com/in/{}",
    "Instagram": "https://instagram.com/{}",
    "Facebook": "https://facebook.com/{}",
    "Reddit": "https://reddit.com/user/{}",
    "YouTube": "https://youtube.com/@{}",
    "TikTok": "https://tiktok.com/@{}",
    "Medium": "https://medium.com/@{}",
    "Dev.to": "https://dev.to/{}",
}


class OSINTTool:
    """
    OSINT Tool for username enumeration across multiple platforms
    """
    
    def __init__(self, timeout: int = 10, verbose: bool = False):
        """
        Initialize the OSINT Tool
        
        Args:
            timeout: Request timeout in seconds
            verbose: Enable verbose output
        """
        self.timeout = timeout
        self.verbose = verbose
        self.results = []
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        })
    
    def print_banner(self):
        """Display tool banner and ethical warning"""
        banner = """
================================================================
           OSINT TOOL - Open Source Intelligence
================================================================
⚠️  ETHICAL USE WARNING:
   - Use only with proper authorization
   - Respect privacy laws and regulations
   - Educational purposes only
   - Do not use for harassment or stalking
================================================================
        """
        print(banner)
    
    def check_platform(self, platform: str, username: str) -> Dict:
        """
        Check if username exists on a specific platform
        
        Args:
            platform: Name of the platform
            username: Username to search for
            
        Returns:
            Dictionary with platform information
        """
        url = PLATFORMS[platform].format(username)
        result = {
            'platform': platform,
            'url': url,
            'found': False,
            'status_code': None,
            'info': {}
        }
        
        try:
            if self.verbose:
                print(f"[*] Checking {platform}...")
            
            response = self.session.get(url, timeout=self.timeout, allow_redirects=True)
            result['status_code'] = response.status_code
            
            # Check if profile exists based on status code and content
            if response.status_code == 200:
                # Additional content validation to reduce false positives
                if self._validate_profile(platform, response.text, username):
                    result['found'] = True
                    result['info'] = self._extract_info(platform, response.text)
                    print(f"✓ {platform}: {url}")
                    if result['info']:
                        for key, value in result['info'].items():
                            print(f"  - {key}: {value}")
                else:
                    print(f"✗ {platform}: Not found")
            else:
                print(f"✗ {platform}: Not found")
                
        except requests.exceptions.Timeout:
            if self.verbose:
                print(f"⚠ {platform}: Request timeout")
            result['error'] = 'Timeout'
        except requests.exceptions.RequestException as e:
            if self.verbose:
                print(f"⚠ {platform}: Error - {str(e)}")
            result['error'] = str(e)
        
        # Rate limiting - be respectful
        time.sleep(0.5)
        
        return result
    
    def _validate_profile(self, platform: str, html: str, username: str) -> bool:
        """
        Validate if the profile actually exists based on page content
        
        Args:
            platform: Platform name
            html: HTML content of the page
            username: Username being searched
            
        Returns:
            Boolean indicating if profile exists
        """
        # Simple validation - can be enhanced
        error_indicators = [
            'page not found',
            '404',
            'doesn\'t exist',
            'not available',
            'suspended',
            'no such user'
        ]
        
        html_lower = html.lower()
        for indicator in error_indicators:
            if indicator in html_lower:
                return False
        
        # Check if username appears in the page
        if username.lower() in html_lower:
            return True
        
        return True  # Default to true if no error indicators found
    
    def _extract_info(self, platform: str, html: str) -> Dict:
        """
        Extract basic information from profile page
        
        Args:
            platform: Platform name
            html: HTML content of the page
            
        Returns:
            Dictionary with extracted information
        """
        info = {}
        
        # This is a simplified extraction - real implementation would use
        # proper HTML parsing and platform-specific selectors
        # For educational purposes, we keep it simple
        
        if platform == "GitHub":
            # Simple regex-based extraction (for demo)
            name_match = re.search(r'<span.*?itemprop="name".*?>(.*?)</span>', html)
            if name_match:
                info['Name'] = name_match.group(1).strip()
        
        return info
    
    def search_username(self, username: str) -> List[Dict]:
        """
        Search for username across all platforms
        
        Args:
            username: Username to search for
            
        Returns:
            List of results for each platform
        """
        print(f"\n[*] Searching for username: {username}")
        print(f"[*] Checking {len(PLATFORMS)} platforms...\n")
        
        self.results = []
        
        for platform in PLATFORMS:
            result = self.check_platform(platform, username)
            self.results.append(result)
        
        return self.results
    
    def export_results(self, username: str, filename: Optional[str] = None) -> str:
        """
        Export results to JSON file
        
        Args:
            username: Username that was searched
            filename: Output filename (optional)
            
        Returns:
            Path to the exported file
        """
        if filename is None:
            filename = f"{username}_osint_results.json"
        
        export_data = {
            'timestamp': datetime.now().isoformat(),
            'username': username,
            'total_platforms': len(PLATFORMS),
            'found_count': sum(1 for r in self.results if r['found']),
            'results': self.results
        }
        
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(export_data, f, indent=2, ensure_ascii=False)
        
        return filename
    
    def print_summary(self):
        """Print search summary"""
        found_count = sum(1 for r in self.results if r['found'])
        
        print(f"\n[+] Search completed!")
        print(f"[+] Found {found_count} profile(s) out of {len(PLATFORMS)} platforms")


def run_demo():
    """
    Run demo mode with sample data
    """
    print("""
================================================================
                       DEMO MODE
================================================================
This demo shows sample output without making actual requests.
Use --username flag to perform real searches (with authorization).
================================================================
    """)
    
    demo_results = [
        {
            'platform': 'GitHub',
            'url': 'https://github.com/johndoe',
            'found': True,
            'info': {
                'Name': 'John Doe',
                'Bio': 'Software Developer',
                'Location': 'San Francisco, CA',
                'Public Repos': '25',
                'Followers': '150'
            }
        },
        {
            'platform': 'Twitter',
            'url': 'https://twitter.com/johndoe',
            'found': True,
            'info': {}
        },
        {
            'platform': 'LinkedIn',
            'url': 'https://linkedin.com/in/johndoe',
            'found': False,
            'info': {}
        },
        {
            'platform': 'Reddit',
            'url': 'https://reddit.com/user/johndoe',
            'found': True,
            'info': {
                'Karma': '5,420'
            }
        },
    ]
    
    print("\n[*] Searching for username: johndoe (DEMO)")
    print(f"[*] Checking {len(PLATFORMS)} platforms...\n")
    
    for result in demo_results:
        if result['found']:
            print(f"✓ {result['platform']}: {result['url']}")
            if result['info']:
                for key, value in result['info'].items():
                    print(f"  - {key}: {value}")
        else:
            print(f"✗ {result['platform']}: Not found")
        time.sleep(0.3)  # Simulate delay
    
    print(f"\n[+] Demo completed!")
    print(f"[+] Found {sum(1 for r in demo_results if r['found'])} profile(s)")
    print("\n[*] To run actual searches, use: python main.py --username <username>")


def main():
    """Main function"""
    parser = argparse.ArgumentParser(
        description='OSINT Tool - Username enumeration across social media platforms',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python main.py --demo                         # Run demo mode
  python main.py -u johndoe                     # Search for username
  python main.py -u johndoe -o results.json     # Search and save to file
  python main.py -u johndoe -v                  # Search with verbose output

⚠️  WARNING: Use only with proper authorization!
        """
    )
    
    parser.add_argument(
        '-u', '--username',
        help='Username to search for',
        type=str
    )
    
    parser.add_argument(
        '-d', '--demo',
        help='Run in demo mode with sample data',
        action='store_true'
    )
    
    parser.add_argument(
        '-o', '--output',
        help='Output file for results (JSON format)',
        type=str
    )
    
    parser.add_argument(
        '-v', '--verbose',
        help='Enable verbose output',
        action='store_true'
    )
    
    parser.add_argument(
        '-t', '--timeout',
        help='Request timeout in seconds (default: 10)',
        type=int,
        default=10
    )
    
    args = parser.parse_args()
    
    # Check if demo mode
    if args.demo:
        run_demo()
        return
    
    # Validate username argument
    if not args.username:
        parser.print_help()
        print("\n⚠️  Error: Please provide a username or use --demo flag")
        sys.exit(1)
    
    # Create OSINT tool instance
    tool = OSINTTool(timeout=args.timeout, verbose=args.verbose)
    
    # Print banner
    tool.print_banner()
    
    # Perform search
    try:
        tool.search_username(args.username)
        
        # Print summary
        tool.print_summary()
        
        # Export results if requested
        if args.output:
            filepath = tool.export_results(args.username, args.output)
            print(f"[+] Results saved to: {filepath}")
        else:
            # Auto-save with default name
            filepath = tool.export_results(args.username)
            print(f"[+] Results saved to: {filepath}")
        
    except KeyboardInterrupt:
        print("\n\n[!] Search interrupted by user")
        sys.exit(0)
    except Exception as e:
        print(f"\n[!] Error: {str(e)}")
        if args.verbose:
            import traceback
            traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()
