#!/usr/bin/env python3
"""Writes what Munkin downloads into site/:

  assets.json   uBlock Origin's catalogue of filter lists, plus our own list
  munkin.txt    our own list
  bangs.json    Kagi's bangs, in the format that the browser reads
"""

import configparser
import json
import os
import pathlib
import re
import shutil
import sys
import urllib.parse
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parent
SITE = ROOT / 'site'
BASE_URL = 'https://nivek-sh.github.io/munkin-filters/'

# The browser says which uBlock Origin it has, so the catalogue always matches.
DEPS_URL = 'https://raw.githubusercontent.com/nivek-sh/munkin-browser/munkin/deps.ini'
CATALOGUE_URL = 'https://raw.githubusercontent.com/imputnet/uBlock/refs/tags/%s/assets/assets.json'
BANGS_REPO = 'kagisearch/bangs'

OWN_LIST = 'munkin-filters'
CATEGORIES = {'AI Chatbots': 'ai'}
FLAGS = {
    'open_base_path': 1,
    'open_snap_domain': 2,
    'url_encode_placeholder': 4,
    'url_encode_space_to_plus': 8,
}


def fetch(url):
    request = urllib.request.Request(url)
    token = os.environ.get('GH_TOKEN')
    # Without it, GitHub's API has few requests for each address.
    if token and url.startswith('https://api.github.com/'):
        request.add_unredirected_header('Authorization', f'Bearer {token}')
    with urllib.request.urlopen(request, timeout=60) as response:
        return response.read().decode('utf-8')


def require(condition, message):
    if not condition:
        sys.exit(f'error: {message}')


def build_catalogue():
    deps = configparser.RawConfigParser()
    deps.read_string(fetch(DEPS_URL))
    version = deps['ublock_origin']['version']
    require(re.fullmatch(r'[0-9.]+(-[0-9]+)?', version), f'bad uBlock version: {version}')
    source = json.loads(fetch(CATALOGUE_URL % version))
    require('easylist' in source and 'ublock-filters' in source,
            'the catalogue has no main lists')

    source['assets.json']['contentURL'] = [BASE_URL + 'assets.json',
                                           'assets/assets.json']
    catalogue = {}
    for key, entry in source.items():
        if key == 'helium-annoyances':
            catalogue[OWN_LIST] = {
                'content': 'filters',
                'group': 'default',
                'title': 'Munkin filters',
                'contentURL': [BASE_URL + 'munkin.txt', 'assets/munkin/munkin.txt'],
                'supportURL': 'https://github.com/nivek-sh/munkin-filters',
            }
        catalogue[key] = entry
    require(OWN_LIST in catalogue, 'there was no place for our own list')

    for key, entry in catalogue.items():
        urls = entry['contentURL']
        urls = urls if isinstance(urls, list) else [urls]
        require(any(url.startswith('https://') for url in urls),
                f'{key} is not downloaded from anywhere')
    print(f'uBlock {version}: {len(catalogue)} lists')
    return catalogue


def bang(source, taken):
    url = source['u']
    if '{{{s}}}' not in url:
        return None
    triggers = [source['t']] if 't' in source else []
    triggers += source.get('ts', [])
    triggers = {trigger.lower() for trigger in triggers} - taken
    if not triggers:
        return None
    taken |= triggers
    result = {
        's': source['s'],
        'ts': sorted(triggers, key=lambda trigger: (len(trigger), trigger)),
        'u': url.replace('{{{s}}}', '{searchTerms}'),
    }
    flags = sum(FLAGS.get(flag.lower(), 0) for flag in source.get('fmt', []))
    if flags:
        result['f'] = flags
    if source.get('sc') in CATEGORIES:
        result['sc'] = CATEGORIES[source['sc']]
    return result


def is_usable(source):
    # A pattern for the text isn't supported by the browser.
    if 'x' in source:
        return False
    url = urllib.parse.urlsplit(source['u'])
    host = url.hostname or ''
    return url.scheme in ('http', 'https') and host != 'kagi.com' and \
        not host.endswith('.kagi.com')


def build_bangs():
    # Only what Kagi has released, not whatever is in the repository.
    release = json.loads(fetch(
        f'https://api.github.com/repos/{BANGS_REPO}/releases/latest'))
    tag = release['tag_name']
    require(re.fullmatch(r'[0-9A-Za-z._-]+', tag), f'bad tag: {tag}')
    raw = f'https://raw.githubusercontent.com/{BANGS_REPO}/refs/tags/{tag}/'

    taken = set()
    own = json.loads((ROOT / 'bangs.json').read_text('utf-8'))
    bangs = [bang(source, taken) for source in own]
    require(all(bangs), 'one of our bangs is broken')
    bangs += [bang(source, taken)
              for source in json.loads(fetch(raw + 'data/bangs.json'))
              if is_usable(source)]
    bangs = [entry for entry in bangs if entry]

    # Something is wrong if most of them, or the best known, are gone.
    require(len(bangs) > 8000, f'only {len(bangs)} bangs')
    hosts = {trigger: urllib.parse.urlsplit(entry['u']).hostname
             for entry in bangs for trigger in entry['ts']}
    for trigger, domain in {'w': 'wikipedia.org', 'yt': 'youtube.com',
                            'g': 'google.com', 'gh': 'github.com'}.items():
        host = hosts.get(trigger) or ''
        require(host == domain or host.endswith('.' + domain),
                f'!{trigger} goes to {host}')

    bangs.sort(key=lambda entry: (len(entry['ts'][0]), entry['ts'][0]))
    notice = ''.join(f'// {line}'.rstrip() + '\n'
                     for line in fetch(raw + 'LICENSE').splitlines())
    print(f'Kagi {tag}: {len(bangs)} bangs')
    return (f'// Made from https://github.com/{BANGS_REPO} {tag}. Do not edit.\n//\n'
            + notice + '[\n'
            + ',\n'.join(json.dumps(entry, ensure_ascii=False, separators=(',', ':'))
                         for entry in bangs) + '\n]\n')


def main():
    catalogue = build_catalogue()
    bangs = build_bangs()
    SITE.mkdir(exist_ok=True)
    (SITE / 'assets.json').write_text(
        json.dumps(catalogue, ensure_ascii=False, indent=1) + '\n', 'utf-8', newline='\n')
    (SITE / 'bangs.json').write_text(bangs, 'utf-8', newline='\n')
    shutil.copyfile(ROOT / 'filters' / 'munkin.txt', SITE / 'munkin.txt')


if __name__ == '__main__':
    main()
