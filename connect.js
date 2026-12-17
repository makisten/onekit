// Fragment-only navigation. No analytics, cookies, or network requests.
const choices = [...document.querySelectorAll(".choices a")]
const section = document.getElementById("install")
function showActive(scroll) {
  const selected=choices.find(a=>a.hash===location.hash)
  const active=selected || choices.find(a=>a.hasAttribute("aria-current")) || choices[0]
  for (const link of choices) {
    document.getElementById(link.hash.slice(1)).hidden=link!==active
    if (link===active) link.setAttribute("aria-current","true")
    else link.removeAttribute("aria-current")
  }
  if (scroll && selected) section.scrollIntoView({block:"start"})
}
for (const link of choices) link.addEventListener("click",event=>{
  if(event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return
  event.preventDefault()
  if(location.hash!==link.hash) history.pushState(null,"",link.hash)
  showActive(false)
})
showActive(true)
window.addEventListener("hashchange",()=>showActive(true))
const copy=document.getElementById("copy")
copy.hidden=false
copy.setAttribute("aria-live","polite")
copy.addEventListener("click",async()=>{
  const field=document.querySelector(".addr input")
  try {
    await navigator.clipboard.writeText(field.value)
    copy.textContent="복사 완료"
  } catch {
    field.focus()
    field.select()
    copy.textContent="직접 복사"
  }
  setTimeout(()=>{copy.textContent="주소 복사"},2400)
})
