#!/usr/bin/env python3
"""URL parser — scheme, host, port, path, query, fragment."""
import sys,re

def parse_url(url):
    m=re.match(r'^(?:([a-z][a-z0-9+.-]*):)?(?://([^/?#]*))?([^?#]*)(?:\?([^#]*))?(?:#(.*))?$',url,re.I)
    if not m:return None
    scheme,authority,path,query,fragment=m.groups()
    host=port=user=None
    if authority:
        if '@' in authority:user,authority=authority.rsplit('@',1)
        if ':' in authority:host,p=authority.rsplit(':',1);port=int(p)
        else:host=authority
    params={}
    if query:
        for pair in query.split('&'):
            if '=' in pair:k,v=pair.split('=',1);params[k]=v
            else:params[pair]=''
    return{'scheme':scheme,'host':host,'port':port,'path':path or'/','query':params,'fragment':fragment,'user':user}

def build_url(scheme='https',host='',port=None,path='/',query=None,fragment=None,user=None):
    url=f"{scheme}://"
    if user:url+=f"{user}@"
    url+=host
    if port:url+=f":{port}"
    url+=path
    if query:url+='?'+'&'.join(f"{k}={v}" for k,v in query.items())
    if fragment:url+=f"#{fragment}"
    return url

def main():
    if len(sys.argv)>1 and sys.argv[1]=="--test":
        r=parse_url("https://user:pass@example.com:8080/path?key=val&a=b#frag")
        assert r['scheme']=='https' and r['host']=='example.com' and r['port']==8080
        assert r['path']=='/path' and r['query']=={'key':'val','a':'b'}
        assert r['fragment']=='frag' and r['user']=='user:pass'
        r2=parse_url("http://localhost/")
        assert r2['host']=='localhost' and r2['port'] is None
        r3=parse_url("ftp://files.example.com/pub/file.txt")
        assert r3['scheme']=='ftp' and r3['path']=='/pub/file.txt'
        # Build
        url=build_url('https','api.example.com',443,'/v1/users',{'page':'1'},'top')
        assert 'https://api.example.com:443/v1/users?page=1#top'==url
        print("All tests passed!")
    else:
        url=sys.argv[1] if len(sys.argv)>1 else "https://example.com:8080/path?q=test#sec"
        print(parse_url(url))
if __name__=="__main__":main()
