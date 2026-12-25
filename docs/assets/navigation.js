// Material uses hidden checkboxes and labels for the drawer and search.
// Keep those controls and expose the same state to keyboard and screen readers.
(() => {
  const ru = document.documentElement.lang === 'ru'
  const drawer = document.getElementById('__drawer')
  const navigation = document.querySelector('.md-nav--primary')
  const search = document.getElementById('__search')
  const query = document.querySelector('.md-search__input')
  const narrow = matchMedia('(max-width: 76.234375em)')

  // Search and shared links can point inside nested device tabs. The film
  // player handles scrolling to a chapter once its panel is visible.
  function revealTab() {
    // The browser sets :target after these scripts have initialized.
    let id
    try { id = decodeURIComponent(location.hash.slice(1)) } catch { return }
    if (!id) return
    const target = document.getElementById(id)
    if (!target) return
    let changed = false
    for (let panel = target.closest('.tabbed-block'); panel; panel = panel.parentElement.closest('.tabbed-block')) {
      const tabs = panel.closest('.tabbed-set')
      const index = [...panel.parentElement.children].indexOf(panel)
      const input = tabs.querySelectorAll(':scope > input')[index]
      if (input && !input.checked) {
        input.click()
        changed = true
      }
    }
    if (changed && !target.closest('.lesson')) target.scrollIntoView()
  }
  revealTab()
  window.addEventListener('hashchange', revealTab)

  // Material wraps tables during initialization. Only overflowing regions
  // need an extra Tab stop for horizontal scrolling.
  window.addEventListener('load', () => {
    const sizes = new ResizeObserver(entries => {
      for (const { target } of entries) {
        target.tabIndex = target.scrollWidth > target.clientWidth ? 0 : -1
      }
    })
    document.querySelectorAll('article .md-typeset__scrollwrap, article pre > code').forEach(box => sizes.observe(box))
  })

  function button(label, name) {
    label.tabIndex = 0
    label.setAttribute('role', 'button')
    if (name) label.setAttribute('aria-label', name)
    label.addEventListener('keydown', event => {
      if (event.target !== label || ![' ', 'Enter'].includes(event.key)) return
      event.preventDefault()
      event.stopPropagation()
      label.click()
    })
  }

  const searchButton = document.querySelector('header label[for="__search"]')
  if (query && searchButton) {
    button(searchButton, query.getAttribute('aria-label'))
    document.querySelector('.md-search-result__meta').setAttribute('role', 'status')
    search.addEventListener('change', () => {
      if (!search.checked && searchButton.offsetWidth) searchButton.focus()
    })
    // Material listens to keyup. Paste and some mobile keyboards only fire input.
    query.addEventListener('input', event => {
      if (!event.isComposing) query.dispatchEvent(new KeyboardEvent('keyup'))
    })
  }

  if (!navigation) return
  const menu = document.querySelector('header label[for="__drawer"]')
  button(menu, navigation.getAttribute('aria-label'))
  const close = document.createElement('button')
  close.type = 'button'
  close.className = 'drawer-close'
  close.setAttribute('aria-label', ru ? 'Закрыть меню' : 'Close menu')
  close.textContent = '×'
  close.addEventListener('click', () => drawer.click())
  navigation.append(close)
  for (const link of navigation.querySelectorAll('.md-nav__link--active')) {
    link.setAttribute('aria-current', 'page')
  }
  // The mobile contents list puts the steps from all device tabs in one list.
  for (const link of navigation.querySelectorAll('.md-nav--secondary a[href^="#"]')) {
    const heading = document.getElementById(decodeURIComponent(link.hash.slice(1)))
    const platform = heading?.querySelector('.step-platform')
    if (platform) link.querySelector('.md-ellipsis').append(platform.textContent)
  }
  const controls = [...navigation.querySelectorAll('label.md-nav__link[for]')]
  for (const label of controls) {
    const title = label.textContent.trim() || label.parentElement.querySelector('a')?.textContent.trim()
    button(label, label.htmlFor === '__toc' ? (ru ? 'Содержание, ' : 'Contents, ') + title : title)
  }
  const back = [...navigation.querySelectorAll('label.md-nav__title[for]')]
  for (const label of back) {
    if (label.htmlFor !== '__drawer') button(label, (ru ? 'Назад, ' : 'Back, ') + label.textContent.trim())
  }

  function update() {
    const open = narrow.matches && drawer.checked
    menu.setAttribute('aria-expanded', open)
    for (const element of document.querySelectorAll('header, .md-content, footer, .md-top')) {
      element.inert = open
    }
    for (const label of controls) {
      label.setAttribute('aria-expanded', label.control.checked)
    }
    // A submenu covers its parent on phones. Keep the covered links out of Tab.
    for (const link of navigation.querySelectorAll('a, label[role=button]')) {
      const panel = link.closest('nav')
      link.inert = narrow.matches && !!panel.querySelector(':scope > ul > li > .md-nav__toggle:checked')
    }
  }
  update()
  narrow.addEventListener('change', () => {
    if (!narrow.matches && drawer.checked) drawer.click()
    else update()
  })
  function focusPanel(target) {
    // During Material's slide the new title is still a drawer-width offscreen.
    // Scrolling it into focus would move the whole sidebar out of view.
    target.focus({ preventScroll: true })
    const list = target.closest('nav').querySelector(':scope > ul')
    const row = target.closest('li')?.parentElement === list
      ? target
      : list.querySelector(':scope > .md-nav__item--active')
    if (!row) return
    const bounds = list.getBoundingClientRect()
    const item = row.getBoundingClientRect()
    if (item.top < bounds.top) list.scrollTop += item.top - bounds.top
    else if (item.bottom > bounds.bottom) list.scrollTop += item.bottom - bounds.bottom
  }
  navigation.addEventListener('change', event => {
    update()
    if (!narrow.matches) return
    const labels = event.target.checked ? back : controls
    const target = labels.find(label => label.control === event.target)
    if (target) focusPanel(target)
  })

  function showDrawer() {
    update()
    if (drawer.checked && narrow.matches) {
      const active = back.findLast(label => label.control?.checked && label.control !== drawer && !label.inert)
      focusPanel(active || navigation.querySelector('a'))
    } else menu.focus({ preventScroll: true })
  }

  // Material replaces history.state when the viewport changes. Remember the
  // temporary entry across rotation until Back or a link consumes it.
  let drawerEntry = false
  drawer.addEventListener('change', () => {
    showDrawer()
    if (drawer.checked && narrow.matches) {
      if (!drawerEntry) history.pushState({ drawer: true }, '')
      drawerEntry = true
    } else if (drawerEntry) {
      drawerEntry = false
      history.back()
    }
  })
  window.addEventListener('popstate', event => {
    const open = narrow.matches && !!event.state?.drawer
    drawerEntry = open
    if (drawer.checked === open) return
    drawer.checked = open
    drawer.dispatchEvent(new Event('change', { bubbles: true }))
  })
  navigation.addEventListener('click', event => {
    const link = event.target.closest('a[href]')
    if (!link || !drawerEntry || event.defaultPrevented || link.target ||
        event.button || event.ctrlKey || event.metaKey || event.altKey || event.shiftKey) return
    // Replace the temporary entry so Back returns directly to the reading position.
    event.preventDefault()
    drawerEntry = false
    history.replaceState(null, '')
    drawer.click()
    location.replace(link.href)
  })
  document.addEventListener('keydown', event => {
    if (event.key === 'Escape' && drawer.checked) drawer.click()
  })
})()
