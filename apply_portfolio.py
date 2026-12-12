#!/usr/bin/env python3
"""Install replacement portfolio pages and generate evidence images from the existing public report PDFs.
Run from anywhere: python apply_portfolio.py /path/to/Roaa-838.github.io
No network, no Git commits or pushes. All existing assets and four case studies are preserved.
"""
from pathlib import Path
from html import escape
import argparse, json, re, shutil, tempfile
from datetime import datetime, timezone
import fitz

HERE=Path(__file__).resolve().parent
SITE=HERE/'site'
REPORTS=json.loads((SITE/'report_manifest.json').read_text(encoding='utf-8'))
CAPTION=re.compile(r'^\s*(?:fig(?:ure)?\.?|table)\s*[A-Z]?\d+(?:[.:\s]|$)', re.I)

def extract_report(pdf, slug, dest):
    dest.mkdir(parents=True,exist_ok=True)
    out=[]; seen=set()
    with fitz.open(pdf) as doc:
        candidates=[]; pages=[]
        for i,page in enumerate(doc):
            text=page.get_text('text'); captions=[line.strip()[:220] for line in text.splitlines() if CAPTION.match(line)]
            if captions and i>0: pages.append((i,captions))
            for info in page.get_image_info(xrefs=True):
                xref=info.get('xref',0); rect=fitz.Rect(info['bbox']) & page.rect
                w,h=info['width'],info['height']
                if not xref or xref in seen or w<240 or h<150 or rect.width<100 or rect.height<60: continue
                seen.add(xref)
                # Rank large visualizations first; prioritize the independently inspected SHAP and surrogate images.
                priority=2 if slug=='loan-default' and xref in (8,11) else 1
                candidates.append((priority,rect.get_area(),i,xref,rect,w,h))
        candidates.sort(key=lambda x:(-x[0],-x[1],x[2]))
        if slug=='loan-default': candidates.sort(key=lambda x: (0 if x[3]==8 else 1 if x[3]==11 else 2, -x[1]))
        for _,_,i,xref,rect,w,h in candidates[:3]:
            page=doc[i]; scale=min(3,max(1.5,1100/max(rect.width,rect.height)))
            name=f'{slug}-p{i+1}-image-{xref}.png'
            page.get_pixmap(matrix=fitz.Matrix(scale,scale),clip=rect,alpha=False).save(dest/name)
            label='Original embedded report visual'
            # Only these two PDF object figures were visually inspected in the source review.
            if slug=='loan-default' and xref==8: label='SHAP summary: debt-settlement flag dominates the original model explanation'
            if slug=='loan-default' and xref==11: label='Global surrogate tree: debt-settlement flag is the root split'
            out.append(dict(file=name,page=i+1,label=label,kind='image',xref=xref))
        # Vector charts and tables often have no raster XObject. Preserve the actual page, including context,
        # instead of guessing a crop or pretending a vector chart was extracted.
        selected_pages={x['page']-1 for x in out}
        if not out:
            for i,captions in pages[:3]:
                page=doc[i]; scale=min(2,1250/max(page.rect.width,page.rect.height))
                name=f'{slug}-p{i+1}-page.png'; page.get_pixmap(matrix=fitz.Matrix(scale,scale),alpha=False).save(dest/name)
                out.append(dict(file=name,page=i+1,label='Original report page with figure/table caption',kind='page'))
        elif len(out)<3:
            for i,captions in pages:
                if i in selected_pages: continue
                page=doc[i]; scale=min(2,1250/max(page.rect.width,page.rect.height))
                name=f'{slug}-p{i+1}-page.png'; page.get_pixmap(matrix=fitz.Matrix(scale,scale),alpha=False).save(dest/name)
                out.append(dict(file=name,page=i+1,label='Original report page with figure/table caption',kind='page'))
                if len(out)>=3: break
    return out

def figure(item,pdf,base):
    src=base+'assets/research-figures/'+item['file']; href=base+'assets/'+pdf+'#page='+str(item['page']); label=escape(item['label']); page=item['page']
    cls='figure page-preview' if item['kind']=='page' else 'figure'
    return f'<figure class="{cls}"><a href="{src}"><img src="{src}" alt="{label}, page {page}" loading="lazy" decoding="async"></a><figcaption>{label} · <a href="{href}">Source PDF, p. {page}</a> · <a href="{src}">Full size</a></figcaption></figure>'

def install(repo, dry_run=False):
    repo=repo.resolve(); assets=repo/'assets'; required=['profile.png','sumoflow-results.png','multimodal-rag-architecture.png','ai-comment-generator-architecture.png','cxrray-architecture.png','SUMOFlowAI_Thesis.pdf','Roaa_Raafat_Academic_CV.pdf','Roaa_Raafat_Industry_CV.pdf']+[r['pdf'] for r in REPORTS]
    missing=[f'assets/{p}' for p in required if not (assets/p).is_file()]
    missing += [f'case-studies/{p}.html' for p in ['sumoflow','multimodal','trustrag','astats'] if not (repo/'case-studies'/f'{p}.html').is_file()]
    if missing: raise SystemExit('Repository is missing expected files; nothing changed:\n'+'\n'.join(missing))
    with tempfile.TemporaryDirectory(prefix='portfolio-') as tmp:
        stage=Path(tmp); shutil.copytree(SITE,stage/'site'); s=stage/'site'; outdir=stage/'figures'; outdir.mkdir()
        index=(s/'index.html').read_text(encoding='utf-8'); manifest={}
        for r in REPORTS:
            slug=r['slug']; items=extract_report(assets/r['pdf'],slug,outdir); manifest[slug]={'source':r['pdf'],'figures':items}
            p=s/'case-studies'/f'{slug}.html'; content=p.read_text(encoding='utf-8')
            gallery='<div class="evidence-gallery">'+''.join(figure(x,r['pdf'],'../') for x in items)+'</div>' if items else '<p class="scope">No suitable embedded image or captioned page was automatically identified. See the original PDF for all visuals.</p>'
            content=content.replace(f'<!-- FIGURE_GALLERY:{slug} -->',gallery); p.write_text(content,encoding='utf-8')
            # Use an actual original loan figure on the homepage. Other galleries remain in case studies
            # to keep the landing page fast and avoid tiny unreadable research charts.
            preview=figure(items[0],r['pdf'],'') if items and slug=='loan-default' else ''
            index=index.replace(f'<!-- FIGURE_CARD:{slug} -->',preview)
            print(f'{slug}: {len(items)} visual(s)')
        (s/'index.html').write_text(index,encoding='utf-8'); (outdir/'manifest.json').write_text(json.dumps(manifest,indent=2,ensure_ascii=False),encoding='utf-8')
        if dry_run: print('Dry run successful; no repository changes.'); return
        paths=[Path('index.html'),Path('styles.css')]+[Path('case-studies')/f'{r["slug"]}.html' for r in REPORTS]
        backup=repo.parent/(repo.name+'-portfolio-backup-'+datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%S%fZ'))
        backup.mkdir();
        for rel in paths:
            if (repo/rel).exists(): (backup/rel).parent.mkdir(parents=True,exist_ok=True); shutil.copy2(repo/rel,backup/rel)
        target=assets/'research-figures'
        if target.exists(): shutil.copytree(target,backup/'assets'/'research-figures')
        for rel in paths:
            (repo/rel).parent.mkdir(parents=True,exist_ok=True); shutil.copy2(s/rel,repo/rel)
        shutil.copytree(outdir,target,dirs_exist_ok=True)
        print('Installed replacement pages, CSS, and original report visuals. Backup:',backup)
        print('Review locally, then use git diff / git status before committing.')

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__); parser.add_argument('repository',type=Path); parser.add_argument('--dry-run',action='store_true'); args=parser.parse_args(); install(args.repository,args.dry_run)
