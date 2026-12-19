#!/usr/bin/env python3
"""Deixa clicável todo endereço auditordiscursivas.com.br escrito nos PDFs (regra do Samuel, 19/12/2026).
Uso: python3 fontes/links-pdf/aplica.py arquivo.pdf [...]   (sem argumentos: todos os PDFs de docs/)
     --conferir : só confere; sai com erro se algum endereço estiver sem link.
Não mexe no texto nem no layout: acrescenta o link e um sublinhado fino na cor do texto. Pode rodar de novo."""
import sys,glob,os
import pymupdf
DOM='auditordiscursivas.com.br'
def achar(p):
    W=p.get_text('words'); out=[]; i=0
    while i<len(W):
        t=W[i][4].lstrip('([“"')
        if t.lower().startswith((DOM,'https://'+DOM,'www.'+DOM)):
            r=[pymupdf.Rect(W[i][:4])]; u=t
            while i+1<len(W) and (u.endswith(('?','=','/')) and W[i+1][4].startswith(('treino=','?treino=','cadastro','c='))):
                i+=1; u+=W[i][4]; r.append(pymupdf.Rect(W[i][:4]))
            u=u.rstrip('.,;:)”"')
            out.append((u if u.startswith('http') else 'https://'+u,r))
        i+=1
    return out
def cor(p,r):
    for b in p.get_text('dict',clip=r+(-1,-1,1,1))['blocks']:
        for l in b.get('lines',[]):
            for s in l['spans']:
                if s['text'].strip():
                    c=s['color']; return ((c>>16&255)/255,(c>>8&255)/255,(c&255)/255),s['size']
    return (0,0,0),9
def main():
    a=[x for x in sys.argv[1:] if not x.startswith('--')]; so='--conferir' in sys.argv; falta=0
    for f in a or sorted(glob.glob('docs/**/*.pdf',recursive=True)):
        d=pymupdf.open(f); n=0; ok=0
        for p in d:
            ex=[l for l in p.get_links() if l.get('uri')]
            for u,rs in achar(p):
                for r in rs:
                    if any(l['uri']==u and l['from'].intersects(r) for l in ex): ok+=1; continue
                    n+=1
                    if so: continue
                    c,s=cor(p,r); y=r.y1-s*0.12
                    p.draw_line((r.x0,y),(r.x1,y),color=c,width=max(.5,s*.055))
                    p.insert_link({'kind':pymupdf.LINK_URI,'from':r+(-2,-3,2,3),'uri':u})
        if n and not so:
            d.save(f+'.tmp',garbage=3,deflate=True); d.close(); os.replace(f+'.tmp',f)
        if n or ok: print(f, f'{"FALTAM" if so else "novos"} {n}', f'já tinha {ok}')
        falta+=n if so else 0
    sys.exit(1 if falta else 0)
main()
