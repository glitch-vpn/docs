// The links are usable on their own. Only an explicit request opens a viewer.
(() => {
  const ru = document.documentElement.lang === 'ru'
  const t = (en, russian) => ru ? russian : en
  const dark = () => document.body.dataset.mdColorScheme === 'slate'
  const file = url => url.replace(/-(light|dark)\./, dark() ? '-dark.' : '-light.')
  const links = document.querySelectorAll('.walk a:is(.watch-cut,.cut),a.cut[data-walk]')
  const theme = () => links.forEach(a => { a.href = file(a.href) })
  theme()
  new MutationObserver(theme).observe(document.body, {attributes:true,attributeFilter:['data-md-color-scheme']})
  if (!window.HTMLDialogElement?.prototype.showModal || !Array.prototype.findLastIndex) return

  const clock = seconds => Math.floor(seconds/60)+':'+String(Math.floor(seconds%60)).padStart(2,'0')
  const el = (name, cls, text='') => {
    const e = document.createElement(name)
    e.className = cls
    e.textContent = text
    return e
  }
  function open(link) {
    const walk = link.closest('.walk') || document.querySelector('.walk[data-tab="'+link.dataset.walk+'"]')
    const movie = walk.querySelector('.watch-cut').href
    const groups = JSON.parse(walk.querySelector('.reel').dataset.frames)
    const plainTitle = h => {
      const copy = h.cloneNode(true)
      copy.querySelectorAll('.ordinal,.visually-hidden,.headerlink').forEach(e=>e.remove())
      return copy.textContent.trim()
    }
    const steps = [...walk.querySelectorAll('.task')]
    const title = plainTitle(document.querySelector('article h1'))
    const headings = steps.map(s=>s.querySelector('h3')).map(h=>h ? plainTitle(h) : title)
    const instructions = steps.map(section=>
      [...section.querySelectorAll('.beat p')].map(p=>p.textContent.trim()).join(' '))
    const frames = groups.flatMap((group,i)=>group.map(frame=>({...frame,chapter:i})))
    const initial = Number(link.dataset.frame || 0)
    const chapter = frames[initial].chapter
    const dlg = el('dialog','cinema')
    const top = el('div','cinema-head')
    const block = walk.closest('.tabbed-block')
    const index = block ? [...block.parentNode.children].indexOf(block) : -1
    const tab = walk.closest('.tabbed-set')?.querySelectorAll(':scope > input')[index]?.labels[0]
    const platform = tab?.textContent.trim()
    const name = el('h2')
    const examples = new Map()
    for (const example of links) {
      const standalone = example.dataset.walk===walk.dataset.tab
      const source = standalone ? example.closest('p') :
        example.closest('.walk')===walk && example.closest('details')
      if (!source) continue
      const copy = source.cloneNode(true)
      copy.querySelectorAll('.proof,summary').forEach(node=>node.remove())
      examples.set(Number(example.dataset.frame), {
        platform:example.dataset.platform,
        text:copy.textContent.trim()
      })
    }
    const screen = el('div','projection')
    const image = el('img','')
    const video = el('video','')
    const list = el('nav','scenes')
    const status = el('div','cue')
    const notes = el('details','notes')
    const summary = el('summary','cue')
    const note = el('p','')
    notes.append(summary,note)
    const bar = el('div','desk')
    const progress = el('input','')
    const time = el('span','clock')
    const alert = el('div','failure')
    const expand = el('a','', '↗')
    const button = (glyph,label,click) => {
      const node = el('button','',glyph)
      node.title = label
      node.setAttribute('aria-label',label)
      node.onclick = click
      return node
    }
    const close = button('×',t('Close','Закрыть'),()=>dlg.close())
    const back = button('‹',t('Previous screen','Предыдущий экран'),()=>still(at-1))
    const forward = button('›',t('Next screen','Следующий экран'),()=>still(at+1))
    const play = button('▶',t('Play','Смотреть'),toggle)
    const end = Number(walk.querySelector('.reel').dataset.seconds)
    const chapters = groups.map((group,i)=>{
      const b = button(String(i+1).padStart(2,'0')+'   '+headings[i],headings[i],()=>still(frames.findIndex(f=>f.chapter===i)))
      list.append(b,el('p','script',instructions[i]))
      return b
    })
    dlg.setAttribute('aria-label',title)
    list.setAttribute('aria-label',t('Steps','Шаги'))
    status.setAttribute('aria-live','polite')
    summary.setAttribute('aria-live','polite')
    alert.setAttribute('role','status')
    video.muted = true
    video.playsInline = true
    video.preload = 'none'
    video.setAttribute('aria-label',t('Silent demonstration','Видео без звука'))
    expand.title = t('Open full-size image','Открыть в исходном размере')
    expand.setAttribute('aria-label',expand.title)
    expand.target = '_blank'
    expand.rel = 'noopener'
    progress.type = 'range'
    progress.min = 0
    progress.max = end
    progress.step = '0.01'
    progress.onkeydown = e=>{
      if (e.key!=='ArrowLeft' && e.key!=='ArrowRight') return
      e.preventDefault()
      seek(Math.max(0,Math.min(end,position+(e.key==='ArrowLeft'?-1:1))))
    }
    progress.setAttribute('aria-label',t('Seek','Перемотка'))
    top.append(name,close)
    screen.append(image,video,alert)
    bar.append(play,progress,time,expand)
    const caption = el('div','caption')
    caption.append(back,status,notes,forward)
    dlg.append(top,screen,caption,list,bar)
    document.body.append(dlg)
    let at = 0, position = 0
    function paint(pos,selected) {
      position = pos
      progress.value = pos
      time.textContent = clock(pos)+' / '+clock(Math.round(end))
      progress.setAttribute('aria-valuetext',time.textContent)
      at = selected ?? Math.max(0,frames.findLastIndex(f=>!f.alternative && f.time <= pos+.001))
      const f = frames[at]
      const result = at===frames.length-1
      const info = (at+1)+' / '+frames.length+'   '+(result ? '✓ '+headings[f.chapter] : f.label)
      if (info!==status.textContent) {
        const example = examples.get(at)
        name.textContent = [title, example?.platform || platform].filter(Boolean).join(' · ')
        dlg.setAttribute('aria-label',name.textContent)
        status.textContent = summary.textContent = info
        const description = example?.text || instructions[f.chapter]
        if (note.textContent!==description) {
          note.textContent = description
          note.scrollTop = 0
        }
        chapters.forEach((button,i)=>{
          if (i===f.chapter) button.setAttribute('aria-current','step')
          else button.removeAttribute('aria-current')
        })
        const active = chapters[f.chapter]
        if (!list.contains(document.activeElement) && (active.offsetTop<list.scrollTop ||
            active.offsetTop+active.offsetHeight>list.scrollTop+list.clientHeight)) {
          list.scrollTop = active.offsetTop
        }
        expand.href = movie.replace(/-(light|dark)\.mp4$/, '-'+f.id+'-$1.webp')
      }
      // Keep keyboard focus on the arrow when reaching either end.
      forward.setAttribute('aria-disabled',String(at===frames.length-1))
      back.setAttribute('aria-disabled',String(at===0))
    }
    const busy = loading=>screen.setAttribute('aria-busy',String(loading))
    function still(i) {
      if (!frames[i]) return
      video.pause()
      video.hidden = true
      image.hidden = false
      alert.textContent = ''
      paint(frames[i].time,i)
      image.alt = note.textContent
      busy(true)
      image.src = expand.href
    }
    function seek(pos) {
      alert.textContent = ''
      if (!video.hasAttribute('src') || video.error) {
        video.preload = 'auto'
        video.src = movie
      }
      video.currentTime = pos
      video.hidden = false
      image.hidden = true
      busy(video.readyState<2 || video.seeking)
      paint(pos)
    }
    function toggle() {
      if (!video.paused) return video.pause()
      seek(position>=end-.05?0:position)
      video.play().catch(e=>{if(e.name!=='AbortError') failed()})
    }
    function failed() {
      if (video.hidden || !dlg.open) return
      still(at)
      alert.textContent = t('Video unavailable. Use the arrows for stills.','Видео недоступно. Листайте кадры стрелками.')
    }
    function playing(on) {
      play.textContent = on?'Ⅱ':'▶'
      play.title = on?t('Pause','Пауза'):t('Play','Смотреть')
      play.setAttribute('aria-label',play.title)
    }
    progress.oninput = () => seek(Number(progress.value))
    video.onerror = failed
    image.onload = ()=>{ if (!image.hidden) busy(false) }
    image.onerror = ()=>{
      if (image.hidden) return
      busy(false)
      alert.textContent=t('Image unavailable','Кадр недоступен')
    }
    video.onwaiting = ()=>{ if (!video.hidden) busy(true) }
    video.onloadeddata = video.onplaying = video.onseeked = ()=>{ if (!video.hidden) busy(false) }
    video.onplay = ()=>playing(true)
    video.onpause = ()=>playing(false)
    video.ontimeupdate = ()=>{ if(!video.hidden) paint(video.currentTime) }
    screen.onclick = toggle
    dlg.onkeydown = e=>{
      if (e.target===progress) return
      if (e.key==='ArrowLeft' || e.key==='ArrowRight') {
        e.preventDefault()
        still(at+(e.key==='ArrowLeft'?-1:1))
      }
    }
    dlg.onclose = ()=>{
      video.onerror = null
      video.hidden = true
      video.pause()
      video.removeAttribute('src')
      video.load()
      dlg.remove()
      link.focus({preventScroll:true})
    }
    dlg.onclick = e=>{if (e.target===dlg) dlg.close()}
    dlg.showModal()
    if (link.classList.contains('watch-cut')) toggle()
    else still(initial)
    list.scrollTop = chapters[chapter].offsetTop
    close.focus()
  }
  links.forEach(link=>{
    link.setAttribute('aria-haspopup','dialog')
    link.addEventListener('click',e=>{
      if (e.ctrlKey || e.shiftKey || e.metaKey || e.altKey) return
      e.preventDefault()
      open(link)
    })
  })
})()
