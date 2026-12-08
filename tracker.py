import argparse
import dns.resolver
import dns.exception

RESOLVERS = {
    'Google': '8.8.8.8',
    'Cloudflare': '1.1.1.1',
    'Quad9': '9.9.9.9',
    'OpenDNS': '208.67.222.222',
}


def track(domain, record_type):
    results = []
    print(f'\nDNS Propagation Tracker: {domain} ({record_type})')
    print('-' * 55)
    for name, ip in RESOLVERS.items():
        resolver = dns.resolver.Resolver(configure=False)
        resolver.nameservers = [ip]
        resolver.lifetime = 5
        try:
            answer = resolver.resolve(domain, record_type, search=False)
            records = tuple(sorted(r.to_text() for r in answer))
            results.append(('OK', records))
            print(f'[OK] {name} ({ip}) | TTL: {answer.rrset.ttl}s')
            for record in records:
                print(f'    {record}')
        except (dns.resolver.NXDOMAIN, dns.resolver.NoAnswer) as error:
            status = 'NXDOMAIN' if isinstance(error, dns.resolver.NXDOMAIN) else 'NO_RECORD'
            results.append((status, ()))
            print(f'[{status}] {name} ({ip})')
        except dns.exception.DNSException as error:
            print(f'[ERROR] {name} ({ip}): {error}')
    print('-' * 55)
    print(f'Resolvers answered: {len(results)}/{len(RESOLVERS)}')
    if len(results) < len(RESOLVERS):
        print('INCONCLUSIVE: Not all resolvers answered.')
    elif len(set(results)) != 1:
        print('DIFFERENT: Resolver responses differ.')
    elif results[0][0] == 'OK':
        print('CONSISTENT: All sampled resolvers returned matching records.')
    else:
        print(f'CONSISTENT: All sampled resolvers returned {results[0][0]}.')
    print('Resolver agreement does not prove worldwide propagation.')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Compare DNS records across public resolvers.')
    parser.add_argument('domain', help='Domain name, e.g. example.com')
    parser.add_argument('--type', type=str.upper, choices=['A', 'AAAA', 'MX', 'NS', 'TXT', 'CNAME', 'SOA', 'CAA'], default='A', help='DNS record type (default: A)')
    args = parser.parse_args()
    track(args.domain.rstrip('.') + '.', args.type)
