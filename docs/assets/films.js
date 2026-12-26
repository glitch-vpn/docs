(() => {
if (!document.querySelector('.lesson')) return
const one = (selector, root = document) => root.querySelector(selector)
const all = (selector, root = document) => [...root.querySelectorAll(selector)]
const show = (element, visible) => {element.hidden = !visible}
const time = t => Math.floor(t / 60) + ':' + String(Math.floor(t % 60)).padStart(2, '0')

const ru = document.documentElement.lang === 'ru'
const word = (en, russian) => ru ? russian : en
function heading(step) {
  const title = one('h3', step).cloneNode(true)
  all('.headerlink, .step-platform', title).forEach(node => node.remove())
  return title.textContent.trim()
}
function instruction(step) {
  const told = one('p', step).cloneNode(true)
  all('.seen', told).forEach(node => node.remove())
  return told.textContent
}
function makePlayer(lesson) {
  const find = selector => one(selector, lesson)
  const video = find('video')
  const cover = find('.still')
  const dot = find('.point')
  const toggle = find('.toggle')
  const slider = find('input')
  const caption = find('.screen-caption')
  const status = find('.notice')
  const chapters = find('.chapters')
  const picker = find('select')
  const [before, after] = all('.pick button',lesson)
  const steps = all('section',lesson)
  const headings = steps.map(heading)
  const cues = steps.flatMap(step => {
    const words = all('strong, code, em',one('p',step))
    return JSON.parse(step.dataset.cues).map(([start,end,label]) => {
      const match = words.findIndex(el => el.textContent === label || el.title === label)
      const mark = match < 0 ? null : words.splice(match,1)[0]
      return {start,end,label,mark}
    })
  })
  const mode = find('.mode')
  mode.hidden = false
  mode.onclick = () => {
    video.pause()
    const reading = lesson.classList.toggle('reading')
    mode.textContent = reading ? word('Show video','С видео') : word('Text only','Только текст')
  }
  all('.in-film',lesson).forEach(link => {
    show(link,true)
    link.onclick = () => {
      mode.click()
      still(steps.indexOf(link.closest('section')))
      lesson.scrollIntoView({block:'start'})
      toggle.focus({preventScroll:true})
    }
  })
  const duration = +lesson.dataset.duration
  let index = -1
  let position = 0
  let preview = true
  let waitForSeek = false
  let broken = false
  let loading

  const paired = lesson.classList.contains('pair')
  const palette = document.body
  const isLight = () => palette.dataset.mdColorScheme === 'default'
  let light = paired && isLight()
  const themed = path => light ? path.replace(/\.(mp4|webp)$/, '.light.$1') : path
  if (paired) {
    const source = one('source',video)
    const original = source.getAttribute('src')
    function applyPalette() {
      const resume = !video.paused
      const at = position
      video.poster = themed(steps[0].dataset.frame)
      source.src = themed(original)
      video.load()
      if (preview) cover.src = themed(steps[Math.max(0,index)].dataset.frame)
      else {
        seek(at)
        if (resume) video.play().catch(error=>{if(error.name!=='AbortError')unavailable()})
      }
    }
    if (light) applyPalette()
    new MutationObserver(()=>{
      if (light===isLight()) return
      light = isLight()
      applyPalette()
    }).observe(palette,{attributes:true,attributeFilter:['data-md-color-scheme']})
  }

  function controls() {
    const playing = !video.paused && !preview
    const replay = video.ended && !preview
    lesson.classList.toggle('playing', playing)
    lesson.classList.toggle('ended', replay)
    toggle.title = playing ? word('Pause','Пауза') : replay ? word('Replay','Смотреть сначала') : word('Play','Смотреть')
    toggle.setAttribute('aria-label', toggle.title)
  }
  function update(t) {
    position = t
    slider.value = t
    slider.style.setProperty('--elapsed', Math.min(100,100*t/duration)+'%')
    slider.setAttribute('aria-valuetext', time(t)+word(' of ',' из ')+time(duration))
    find('.time').textContent = time(t)+' / '+time(duration)
    const current = steps.reduce((selected, step, i) => +step.dataset.time <= t ? i : selected, 0)
    if (current !== index) {
      index = current
      steps.forEach((step, i) => {
        step.classList.toggle('current', i === index)
        if (i===index) chapters.children[i].setAttribute('aria-current','step')
        else chapters.children[i].removeAttribute('aria-current')
      })
      picker.selectedIndex = index
      before.disabled = index === 0
      after.disabled = index === steps.length-1
    }
    let label=headings[index]
    for (const {start,end,label:control,mark} of cues) {
      const active = !preview && t >= start && t < end
      if (mark) mark.classList.toggle('lit', active)
      if (active) label = control
    }
    if(caption.textContent!==label) caption.textContent=label
  }
  function still(i, announce=true) {
    video.pause()
    preview = true
    waitForSeek = false
    const step = steps[i]
    cover.src = themed(step.dataset.frame)
    show(cover,true)
    show(dot,!!step.dataset.x)
    dot.style.left = step.dataset.x+'%'
    dot.style.top = step.dataset.y+'%'
    update(+step.dataset.time)
    controls()
    if (announce && !broken) status.textContent = headings[i] + '. ' + instruction(step)
  }
  function seek(t) {
    preview = false
    show(dot,false)
    update(Math.max(0, Math.min(duration,t)))
    if (video.readyState === 0) {
      waitForSeek = true
      if (video.networkState !== 2) video.load()
    } else {
      video.currentTime = position
      if (!video.seeking) show(cover,false)
    }
  }
  function play() {
    if (broken) return
    if (!video.paused) {
      video.pause()
      return
    }
    if (preview || video.ended) seek(preview ? position : 0)
    video.play().catch(error => {
      if (error.name !== 'AbortError') unavailable()
    })
  }
  function unavailable() {
    broken = true
    still(Math.max(index,0),false)
    show(find('.transport'),false)
    lesson.classList.add('failed')
    status.textContent = word('Video unavailable. Choose a step to see its picture.','Видео недоступно. Выберите шаг, чтобы увидеть снимок экрана.')
  }
  video.addEventListener('loadedmetadata', () => {
    if (waitForSeek) {
      waitForSeek = false
      video.currentTime = position
    }
  })
  video.addEventListener('timeupdate', () => {
    if (!preview && !waitForSeek && !video.seeking) update(video.currentTime)
  })
  video.addEventListener('seeked', () => {
    if (!preview && !waitForSeek) show(cover,false)
  })
  video.addEventListener('playing', () => {
    if (!preview) show(cover,false)
  })
  for (const event of ['play','pause','ended']) video.addEventListener(event,controls)
  for (const event of ['waiting','loadstart']) video.addEventListener(event,()=>{
    clearTimeout(loading)
    loading=setTimeout(()=>lesson.classList.toggle('waiting', !preview && video.readyState<3),450)
  })
  for (const event of ['canplay','pause','error']) video.addEventListener(event,()=>{
    clearTimeout(loading)
    lesson.classList.remove('waiting')
  })
  video.addEventListener('error',unavailable)
  one('source',video).addEventListener('error',unavailable)
  cover.onerror = () => { show(dot,false); show(cover,false) }
  slider.addEventListener('input',()=>seek(+slider.value))
  slider.addEventListener('keydown',event=>{
    if(event.key!=='ArrowRight' && event.key!=='ArrowLeft') return
    event.preventDefault()
    seek(position+(event.key==='ArrowRight'?1:-1)*(event.shiftKey?5:1))
  })
  find('.back').onclick=()=>seek(position-5)
  toggle.onclick=play
  find('.picture').onclick=play
  before.onclick=()=>{still(index-1); if(before.disabled) picker.focus()}
  after.onclick=()=>{still(index+1); if(after.disabled) picker.focus()}
  picker.onchange=()=>{if(picker.selectedIndex>=0) still(picker.selectedIndex)}
  picker.onpointerdown=()=>video.pause()
  const expand = find('.expand')
  if (document.fullscreenEnabled) {
    expand.onclick=async()=>{
      if (document.fullscreenElement) await document.exitFullscreen()
      else await find('.watch').requestFullscreen()
      toggle.focus()
    }
    document.addEventListener('fullscreenchange',()=>{
      expand.title = document.fullscreenElement ? word('Exit full screen','Выйти из полноэкранного режима') : word('Full screen','На весь экран')
      expand.setAttribute('aria-label',expand.title)
    })
  } else show(expand,false)
  steps.forEach((step,i)=>{
    const label = headings[i]
    const item=document.createElement('button')
    item.innerHTML='<span></span><b></b><time></time>'
    item.children[0].textContent=i+1
    item.children[1].textContent=label
    item.children[2].textContent=time(+step.dataset.time)
    item.onclick=()=>still(i)
    chapters.append(item)
    picker.add(new Option((i+1)+' / '+steps.length+'   '+label))
  })
  video.controls=false
  for(const node of [chapters,find('.pick'),find('.transport')]) show(node,true)
  lesson.classList.add('ready')
  still(0,false)
  function reveal() {
    let id
    try { id = decodeURIComponent(location.hash.slice(1)) } catch { return }
    const target = document.getElementById(id)
    const step = steps.findIndex(section => section.contains(target))
    if (step < 0) return
    still(step)
    lesson.scrollIntoView({block:'start'})
  }
  if (location.hash) reveal()
  window.addEventListener('hashchange',reveal)
  return video
}


const movies = all('.lesson').map(makePlayer)
function pause() { movies.forEach(movie=>movie.pause()) }
document.addEventListener('visibilitychange',()=>{ if(document.hidden) pause() })
document.addEventListener('toggle',event=>{
  if(event.target.matches('details[open],dialog[open]')) pause()
},true)
document.addEventListener('change',event=>{
  if (event.target.matches('.tabbed-set > input')) pause()
})
})()
