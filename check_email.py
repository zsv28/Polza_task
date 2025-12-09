import dns.resolver


def check_domain(domain: str) -> str:
    try:
        dns.resolver.resolve(domain, 'MX')
        return "domain is valid"
    except dns.resolver.NXDOMAIN:
        return "domain does not exist"
    except (dns.resolver.NoAnswer, dns.resolver.NoNameservers):
        return "MX records are missing or incorrect"
    except Exception:
        return "MX records are missing or incorrect"


def validate_emails(emails):
    for email in emails:
        if '@' not in email:
            print(f"{email}: invalid email format")
            continue

        domain = email.split('@')[-1]
        status = check_domain(domain)
        print(f"{email}: {status}")


if __name__ == "__main__":
    test_emails = [
        "user@gmail.com",
        "test@ya12345.ru",
        "info@example.org",
        "test@github.io"
    ]
    validate_emails(test_emails)
