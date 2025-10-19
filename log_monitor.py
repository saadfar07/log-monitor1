#!/usr/bin/env python3

from __future__ import print_function
import time
import argparse
import io
import os

def follow(filepath, keywords, polling=1.0):
    # Open file in binary mode then decode lines to preserve offsets.
    with io.open(filepath, 'r', encoding='utf-8', errors='replace') as fh:
        # Seek to the end of file
        fh.seek(0, os.SEEK_END)
        while True:
            line = fh.readline()
            if not line:
                time.sleep(polling)
                continue
            for kw in keywords:
                if kw in line:
                    yield line.rstrip('\n'), kw

def main():
    parser = argparse.ArgumentParser(description='Tail a log file and extract lines with keywords.')
    parser.add_argument('file', help='Path to log file to monitor')
    parser.add_argument('--keyword', '-k', action='append', required=True,
                        help='Keyword to watch for. Can be repeated.')
    parser.add_argument('--out', '-o', default='alerts.log', help='File to write alerts to')
    args = parser.parse_args()

    print('Monitoring:', args.file)
    print('Keywords:', args.keyword)
    try:
        for line, kw in follow(args.file, args.keyword):
            entry = '[{time}] {kw}: {line}'.format(time=time.strftime('%Y-%m-%d %H:%M:%S'),
                                                   kw=kw, line=line)
            # Append to alerts file
            with open(args.out, 'a', encoding='utf-8') as outf:
                outf.write(entry + '\n')
            print('ALERT ->', entry)
    except KeyboardInterrupt:
        print('\nStopping monitor.')

if __name__ == '__main__':
    main()
