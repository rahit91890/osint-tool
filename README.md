# 🔍 OSINT Tool - Open Source Intelligence Gathering

![Python](https://img.shields.io/badge/python-3.7+-blue.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)
![Status](https://img.shields.io/badge/status-educational-yellow.svg)

A Python-based Open Source Intelligence (OSINT) tool designed for educational purposes in cybersecurity. This tool demonstrates how to gather publicly available information from various social media platforms and online sources ethically and legally.

## ⚠️ CRITICAL: Legal & Ethical Disclaimer

**THIS TOOL IS STRICTLY FOR EDUCATIONAL AND AUTHORIZED USE ONLY**

### Legal Requirements

- ✅ **Only use on accounts/profiles you own or have explicit written permission to investigate**
- ✅ **Comply with all applicable laws** (GDPR, CCPA, Computer Fraud and Abuse Act, etc.)
- ✅ **Respect terms of service** of all platforms
- ✅ **Use for legitimate security research, educational purposes, or authorized investigations only**
- ❌ **DO NOT use for stalking, harassment, or unauthorized surveillance**
- ❌ **DO NOT use to violate anyone's privacy**
- ❌ **DO NOT use for illegal activities**
- ❌ **DO NOT scrape or collect data in violation of platform ToS**

### Ethical Guidelines

1. **Informed Consent**: Always obtain permission before investigating individuals
2. **Responsible Disclosure**: Report security vulnerabilities responsibly
3. **Privacy First**: Handle all collected data with utmost care and delete when no longer needed
4. **No Harm**: Never use this tool to cause harm or distress to others
5. **Educational Purpose**: Use this tool to learn about OSINT, not to exploit it

**By using this tool, you agree to use it responsibly and legally. The author assumes no liability for misuse.**

---

## 🎯 Features

### Current Capabilities

- **Username Search**: Search for a username across multiple platforms
- **Profile Information**: Gather publicly available profile data
- **Social Media Discovery**: Find accounts on popular platforms:
  - GitHub
  - Twitter/X
  - LinkedIn
  - Instagram
  - Facebook
  - Reddit
  - YouTube
  - TikTok
  - Medium
  - Dev.to
- **JSON Export**: Save results in structured JSON format
- **CLI Interface**: Easy-to-use command-line interface
- **Rate Limiting**: Respects platform rate limits
- **Error Handling**: Robust error handling and logging

### Demo Mode

The tool includes a demo mode that shows sample data without making actual requests, perfect for learning and testing.

---

## 📦 Installation

### Prerequisites

- Python 3.7 or higher
- pip (Python package manager)
- Internet connection

### Step-by-Step Installation

1. **Clone the repository**:

```bash
git clone https://github.com/rahit91890/osint-tool.git
cd osint-tool
```

2. **Create a virtual environment** (recommended):

```bash
python -m venv venv

# On Windows:
venv\Scripts\activate

# On macOS/Linux:
source venv/bin/activate
```

3. **Install dependencies**:

```bash
pip install -r requirements.txt
```

---

## 💻 Usage

### Basic Usage

```bash
python main.py --username <target_username>
```

### Demo Mode (No Internet Required)

```bash
python main.py --demo
```

### Advanced Options

```bash
python main.py [OPTIONS]

Required Arguments:
  -u, --username USERNAME    Username to search for
  
Optional Arguments:
  -d, --demo                Run in demo mode (no actual requests)
  -o, --output FILE         Save results to JSON file
  -v, --verbose             Enable verbose output
  -t, --timeout SECONDS     Request timeout (default: 10)
  -h, --help                Show help message
```

### Examples

**Search for a username**:
```bash
python main.py --username johndoe
```

**Search with JSON export**:
```bash
python main.py --username johndoe --output results.json
```

**Demo mode with verbose output**:
```bash
python main.py --demo --verbose
```

**Custom timeout**:
```bash
python main.py --username johndoe --timeout 15
```

---

## 📊 Sample Output

```
================================================================
           OSINT TOOL - Open Source Intelligence
================================================================
⚠️  ETHICAL USE WARNING:
   - Use only with proper authorization
   - Respect privacy laws and regulations
   - Educational purposes only
   - Do not use for harassment or stalking
================================================================

[*] Searching for username: johndoe
[*] Checking 10 platforms...

✓ GitHub: https://github.com/johndoe
  - Name: John Doe
  - Bio: Software Developer
  - Location: San Francisco, CA
  - Public Repos: 25
  - Followers: 150

✓ Twitter: https://twitter.com/johndoe
  - Profile Found

✗ LinkedIn: Not found

✓ Reddit: https://reddit.com/user/johndoe
  - Karma: 5,420

[+] Search completed!
[+] Found 3 profiles
[+] Results saved to: johndoe_results.json
```

---

## 🔧 Technical Details

### How It Works

1. **Username Input**: Takes a username as input
2. **Platform Enumeration**: Checks multiple social media platforms
3. **HTTP Requests**: Makes GET requests to profile URLs
4. **Response Analysis**: Analyzes HTTP status codes and page content
5. **Data Extraction**: Extracts publicly available information
6. **Result Compilation**: Compiles results into structured format
7. **Export**: Optionally exports to JSON

### Platforms Checked

- GitHub: `https://github.com/{username}`
- Twitter: `https://twitter.com/{username}`
- LinkedIn: `https://linkedin.com/in/{username}`
- Instagram: `https://instagram.com/{username}`
- Facebook: `https://facebook.com/{username}`
- Reddit: `https://reddit.com/user/{username}`
- YouTube: `https://youtube.com/@{username}`
- TikTok: `https://tiktok.com/@{username}`
- Medium: `https://medium.com/@{username}`
- Dev.to: `https://dev.to/{username}`

### Architecture

```
main.py
├── OSINTTool Class
│   ├── search_username()
│   ├── check_platform()
│   ├── extract_info()
│   └── export_results()
├── Platform Definitions
├── Error Handling
└── CLI Interface
```

---

## 🛡️ Privacy & Security

### Data Handling

- **No Data Storage**: Tool does not store data on external servers
- **Local Processing**: All processing happens locally
- **No Authentication**: Does not require login to any platform
- **No Cookies**: Does not track or store cookies
- **No Personal Data Collection**: Only accesses publicly available information

### Security Best Practices

1. **Use Virtual Environment**: Isolate dependencies
2. **Keep Updated**: Regularly update dependencies
3. **Review Code**: Understand what the code does before running
4. **Secure Storage**: If saving results, encrypt sensitive files
5. **Network Security**: Use VPN if conducting sensitive research

### Rate Limiting

The tool implements basic rate limiting to:
- Avoid overwhelming platforms
- Respect terms of service
- Prevent IP blocking
- Maintain ethical usage patterns

---

## 🎓 Educational Use Cases

1. **Cybersecurity Training**: Learn about information gathering
2. **Digital Footprint Awareness**: Understand your online presence
3. **OSINT Fundamentals**: Study open source intelligence techniques
4. **Privacy Education**: Learn what information is publicly available
5. **Security Research**: Academic research on online privacy
6. **Penetration Testing**: Authorized reconnaissance phase
7. **Threat Intelligence**: Understanding attacker reconnaissance methods

---

## 🚀 Future Enhancements

### Planned Features

- [ ] Email address search
- [ ] Phone number lookup (with proper authorization)
- [ ] Domain/IP investigation
- [ ] Image reverse search integration
- [ ] Breach data checking (using public APIs like HaveIBeenPwned)
- [ ] Advanced filtering and search options
- [ ] Web interface (Flask/Django)
- [ ] API integration for more platforms
- [ ] Machine learning for pattern recognition
- [ ] Timeline visualization
- [ ] Report generation (PDF/HTML)
- [ ] Multi-threaded searching
- [ ] Proxy support
- [ ] Custom platform additions

### Contributing

Contributions are welcome! Please:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

**Please ensure all contributions maintain ethical standards and include appropriate warnings.**

---

## 📚 Resources & Further Learning

### OSINT Resources

- [OSINT Framework](https://osintframework.com/) - Collection of OSINT tools
- [Awesome OSINT](https://github.com/jivoi/awesome-osint) - Curated list of OSINT resources
- [IntelTechniques](https://inteltechniques.com/) - OSINT training and tools
- [Bellingcat](https://www.bellingcat.com/) - Investigative journalism using OSINT

### Privacy & Legal

- [GDPR Information](https://gdpr.eu/)
- [CCPA Overview](https://oag.ca.gov/privacy/ccpa)
- [EFF Privacy](https://www.eff.org/issues/privacy)
- [Computer Fraud and Abuse Act](https://www.justice.gov/jm/criminal-resource-manual-1030-counterfeit-access-device-and-computer-fraud-and-abuse-act)

### Cybersecurity Training

- [TryHackMe OSINT Room](https://tryhackme.com/)
- [Hack The Box](https://www.hackthebox.com/)
- [SANS Cyber Aces](https://www.cyberaces.org/)

---

## 🐛 Troubleshooting

### Common Issues

**Issue**: `ModuleNotFoundError: No module named 'requests'`
- **Solution**: Run `pip install -r requirements.txt`

**Issue**: `TimeoutError` or connection errors
- **Solution**: Check internet connection, increase timeout with `--timeout` flag

**Issue**: All platforms show "Not Found"
- **Solution**: Try demo mode to verify tool works, check if platforms are accessible

**Issue**: Rate limiting or IP blocking
- **Solution**: Wait before retrying, use longer timeouts, consider using proxy

---

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

### MIT License Summary

- ✅ Commercial use allowed
- ✅ Modification allowed
- ✅ Distribution allowed
- ✅ Private use allowed
- ⚠️ Liability and warranty limited

**Important**: While the code is open source, you are still responsible for using it ethically and legally.

---

## 👨‍💻 Author

**Rahit Biswas**

- 🐙 GitHub: [@rahit91890](https://github.com/rahit91890)
- 🌐 Website: [codaphics.com](https://codaphics.com/)
- 💼 LinkedIn: [rahit-biswas](https://www.linkedin.com/in/rahit-biswas-786939153/)

---

## ⭐ Support

If you find this project helpful:

- ⭐ Star this repository
- 🔄 Share with others interested in OSINT
- 📝 Provide feedback and suggestions
- 🐛 Report bugs and issues
- 🤝 Contribute improvements

---

## 🙏 Acknowledgments

- Python `requests` library for HTTP functionality
- The open source community for OSINT tools inspiration
- Cybersecurity educators for ethical hacking guidance
- Privacy advocates for raising awareness

---

## ⚖️ Responsible Disclosure

If you discover security vulnerabilities in this tool:

1. **Do NOT** open a public issue
2. Email the author directly with details
3. Allow reasonable time for fixes
4. Credit will be given for responsible disclosure

---

## 💡 Remember

> "With great power comes great responsibility." - Uncle Ben

**Use this tool ethically, legally, and responsibly.**

OSINT techniques can be powerful for good (security research, journalism, education) or harmful (stalking, harassment, privacy invasion). Choose to be a force for good in the cybersecurity community.

---

## 📞 Contact

For questions, suggestions, or responsible disclosure:

- Open an issue on GitHub
- Email through GitHub profile
- Connect on LinkedIn

**Do NOT request help for unethical or illegal use.**

---

*Last Updated: October 2025*

*Version: 1.0.0*
