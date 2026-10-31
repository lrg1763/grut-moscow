import { useState, useEffect, useLayoutEffect, useRef } from 'react'
import { createPortal } from 'react-dom'
import { NavLink, useLocation } from 'react-router-dom'
import { useLangContext } from '../context/LangContext'
import { SUPPORTED_LANGS } from '../constants'
import { NAV_ROUTES } from '../routeRegistry'
import { langLabels, translations } from '../i18n'
import { normalizePathname } from '../utils/path'
import { IconBurger, IconClose, IconChevronDown } from './HeaderIcons'

export default function Header() {
  const { lang, setLang } = useLangContext()
  const location = useLocation()
  const [menuOpen, setMenuOpen] = useState(false)
  const [menuDropdownOpen, setMenuDropdownOpen] = useState(false)
  const [menuDropdownPosition, setMenuDropdownPosition] = useState({ top: 0, left: 0 })
  const [mobileMenuPickerOpen, setMobileMenuPickerOpen] = useState(false)
  const desktopMenuTriggerRef = useRef(null)
  const mobileMenuPickerTriggerRef = useRef(null)
  const t = translations[lang]
  const base = import.meta.env.BASE_URL
  const headerLogoSrc = `${base}images/logo.svg`
  const normalizedPath = normalizePathname(location.pathname)
  const isMenuGroupActive =
    normalizedPath === '/menu' ||
    normalizedPath === '/menu/download' ||
    normalizedPath === '/cocktails'
  const desktopNavRoutes = NAV_ROUTES.filter(({ path }) => path !== '/menu' && path !== '/cocktails')

  const menuPickerOpen = menuDropdownOpen || mobileMenuPickerOpen

  const closeMenuPicker = () => {
    setMenuDropdownOpen(false)
    setMobileMenuPickerOpen(false)
  }

  const openMenuDropdown = () => {
    setMobileMenuPickerOpen(false)
    setMenuDropdownOpen(true)
  }

  const toggleMobileMenuPicker = () => {
    setMenuDropdownOpen(false)
    setMobileMenuPickerOpen((open) => !open)
  }

  const otherLang = SUPPORTED_LANGS.find((l) => l !== lang) ?? 'en'
  const toggleLang = () => setLang(otherLang)

  useEffect(() => {
    setMenuOpen(false)
    setMenuDropdownOpen(false)
    setMobileMenuPickerOpen(false)
  }, [location.pathname])

  useEffect(() => {
    if (!menuOpen) setMobileMenuPickerOpen(false)
  }, [menuOpen])

  useEffect(() => {
    const open = menuOpen || menuPickerOpen
    const prevBodyOverflow = document.body.style.overflow
    const prevHtmlOverflow = document.documentElement.style.overflow
    document.body.style.overflow = open ? 'hidden' : ''
    document.documentElement.style.overflow = open ? 'hidden' : ''
    return () => {
      document.body.style.overflow = prevBodyOverflow
      document.documentElement.style.overflow = prevHtmlOverflow
    }
  }, [menuOpen, menuPickerOpen])

  useLayoutEffect(() => {
    if (!menuPickerOpen) return
    const trigger = mobileMenuPickerOpen
      ? mobileMenuPickerTriggerRef.current
      : desktopMenuTriggerRef.current
    if (!trigger) return
    const rect = trigger.getBoundingClientRect()
    const gap = 6
    const margin = 8
    let left
    let panelWidth
    let panelHeightEstimate
    if (mobileMenuPickerOpen) {
      panelWidth = Math.min(260, Math.round(window.innerWidth * 0.88))
      panelHeightEstimate = 132
      left = rect.left + rect.width / 2 - panelWidth / 2
      left = Math.max(margin, Math.min(left, window.innerWidth - panelWidth - margin))
    } else {
      panelWidth = 170
      panelHeightEstimate = 140
      const panelMinLeft = margin
      const panelMaxLeft = window.innerWidth - panelWidth - margin
      left = rect.left
      if (left < panelMinLeft) left = panelMinLeft
      if (left > panelMaxLeft) left = panelMaxLeft
    }
    const spaceBelow = window.innerHeight - rect.bottom - gap
    const openAbove = spaceBelow < panelHeightEstimate && rect.top > panelHeightEstimate + gap
    const top = openAbove ? rect.top - panelHeightEstimate - gap : rect.bottom + gap
    setMenuDropdownPosition({ top, left })
  }, [menuPickerOpen, mobileMenuPickerOpen, menuOpen])

  const desktopNavContent = (
    <>
      {desktopNavRoutes.map(({ path, navKey }) => (
        <NavLink
          key={path}
          to={path}
          end={path === '/'}
          className={({ isActive }) => `header__nav-link ${isActive ? 'header__nav-link--active' : ''}`}
          onClick={() => setMenuOpen(false)}
        >
          {t[navKey]}
        </NavLink>
      ))}
      <button
        ref={desktopMenuTriggerRef}
        type="button"
        className={`header__nav-link header__menu-dropdown-trigger ${isMenuGroupActive ? 'header__nav-link--active' : ''}`}
        onClick={() => (menuDropdownOpen ? closeMenuPicker() : openMenuDropdown())}
        aria-label={t.navMenuGroup}
        aria-expanded={menuDropdownOpen}
      >
        <span>{t.navMenuGroup}</span>
        <span className={`lang-switcher__arrow ${menuDropdownOpen ? 'lang-switcher__arrow--open' : ''}`}>
          <IconChevronDown />
        </span>
      </button>
    </>
  )

  const mobileNavContent = (
    <>
      {desktopNavRoutes.map(({ path, navKey }) => (
        <NavLink
          key={path}
          to={path}
          end={path === '/'}
          className={({ isActive }) => `header__nav-link ${isActive ? 'header__nav-link--active' : ''}`}
          onClick={() => setMenuOpen(false)}
        >
          {t[navKey]}
        </NavLink>
      ))}
      <button
        ref={mobileMenuPickerTriggerRef}
        type="button"
        className={`header__nav-link header__menu-dropdown-trigger header__menu-mobile-picker-trigger ${isMenuGroupActive ? 'header__nav-link--active' : ''}`}
        onClick={() => (mobileMenuPickerOpen ? closeMenuPicker() : toggleMobileMenuPicker())}
        aria-label={t.navMenuGroup}
        aria-haspopup="dialog"
        aria-expanded={mobileMenuPickerOpen}
      >
        <span>{t.navMenuGroup}</span>
        <span className={`lang-switcher__arrow ${mobileMenuPickerOpen ? 'lang-switcher__arrow--open' : ''}`}>
          <IconChevronDown />
        </span>
      </button>
    </>
  )

  return (
    <header className="header">
      <div className="header__inner content-column">
        <div className="header__logo-wrap">
          <NavLink
            to="/"
            end
            className="header__logo"
            onClick={() => setMenuOpen(false)}
            aria-label={t.navHome}
          >
            <img src={headerLogoSrc} alt="" className="header__logo-img" width={171} height={87} decoding="async" />
          </NavLink>
        </div>
        <div className="header__nav-wrap">
          <nav className="header__nav" aria-label="Основная навигация">
            {desktopNavContent}
          </nav>
          <nav className="lang-switcher header__nav-lang" aria-label="Выбор языка">
            <button
              type="button"
              className="lang-switcher__trigger"
              onClick={toggleLang}
              aria-label={t.langSectionTitle}
            >
              <span className="lang-switcher__trigger-label">{langLabels[otherLang]}</span>
            </button>
          </nav>
        </div>
        <div className="header__controls">
          <button
            type="button"
            className="header__burger"
            onClick={() => setMenuOpen((v) => !v)}
            aria-label={menuOpen ? 'Закрыть меню' : 'Открыть меню'}
            aria-expanded={menuOpen}
          >
            <span className="header__burger-icon">
              {menuOpen ? <IconClose /> : <IconBurger />}
            </span>
          </button>
        </div>
      </div>
      {createPortal(
        <div
          className={`header__menu-overlay ${menuOpen ? 'header__menu-overlay--open' : ''}`}
          aria-hidden={!menuOpen}
          onClick={() => setMenuOpen(false)}
        >
        <nav
          className="header__menu"
          aria-label="Основная навигация"
          onClick={(e) => e.stopPropagation()}
        >
          <div className="header__menu-brand">
            <NavLink
              to="/"
              end
              className="header__logo"
              onClick={() => setMenuOpen(false)}
              aria-label={t.navHome}
            >
              <img src={headerLogoSrc} alt="" className="header__logo-img" width={171} height={87} decoding="async" />
            </NavLink>
          </div>
          <div className="header__menu-links">
            {mobileNavContent}
          </div>
          <div className="header__menu-controls">
            <button
              type="button"
              className="lang-switcher__trigger header__menu-lang-trigger"
              onClick={toggleLang}
              aria-label={t.langSectionTitle}
            >
              <span className="lang-switcher__trigger-label">{langLabels[otherLang]}</span>
            </button>
          </div>
        </nav>
        </div>,
        document.body,
      )}

      {createPortal(
        <div
          className={`header-menu-modal-overlay ${menuPickerOpen ? 'header-menu-modal-overlay--open' : ''}`}
          aria-hidden={!menuPickerOpen}
          onClick={closeMenuPicker}
        >
        <div
          className={`header-menu-modal ${mobileMenuPickerOpen ? 'header-menu-modal--mobile' : ''}`}
          role="dialog"
          aria-label={t.navMenuGroup}
          aria-modal="true"
          style={{
            top: menuDropdownPosition.top,
            left: menuDropdownPosition.left,
          }}
          onClick={(e) => e.stopPropagation()}
        >
          <div className="header-menu-modal__options">
            <NavLink
              to="/menu"
              className={({ isActive }) =>
                `header-menu-modal__option header-menu-modal__option--nav-main-menu ${isActive ? 'header-menu-modal__option--active' : ''}`
              }
              onClick={() => {
                closeMenuPicker()
                setMenuOpen(false)
              }}
            >
              {t.navMenu}
            </NavLink>
            <NavLink
              to="/cocktails"
              className={({ isActive }) => `header-menu-modal__option ${isActive ? 'header-menu-modal__option--active' : ''}`}
              onClick={() => {
                closeMenuPicker()
                setMenuOpen(false)
              }}
            >
              {t.navCocktails}
            </NavLink>
            <NavLink
              to="/menu/download"
              className={({ isActive }) => `header-menu-modal__option ${isActive ? 'header-menu-modal__option--active' : ''}`}
              onClick={() => {
                closeMenuPicker()
                setMenuOpen(false)
              }}
            >
              {t.downloadMenu}
            </NavLink>
          </div>
        </div>
        </div>,
        document.body,
      )}

    </header>
  )
}
