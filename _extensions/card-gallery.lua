-- On the website, show each card table (first header "Code", with a "Rules"
-- column) as a gallery of card images, and keep the table below it.
-- Other formats and GitHub show the plain table.
local text = pandoc.utils.stringify

function Table(tbl)
  if not quarto.doc.is_format("html:js") then return nil end
  local head = tbl.head.rows[1]
  if not head or text(head.cells[1].contents) ~= "Code" then return nil end
  local col = {}
  for i, c in ipairs(head.cells) do col[text(c.contents)] = i end
  if not (col.Name and (col.Rules or col.Ability)) then return nil end

  local cards = {}
  for _, body in ipairs(tbl.bodies) do
    for _, row in ipairs(body.body) do
      local get = function(k) return col[k] and text(row.cells[col[k]].contents) or "" end
      local alt = get("Name") .. ", "
      if col.Ability then
        alt = alt .. "Stronghold, " .. get("Ability")
      else
        alt = alt .. get("Type") .. ", Cost " .. get("Cost") .. ". " .. get("Rules")
      end
      local img = pandoc.Image({ pandoc.Str(alt) }, "assets/cards/" .. get("Code"):lower() .. ".png", "",
        { width = "238", height = "333", loading = "lazy" })
      table.insert(cards, pandoc.Div({ pandoc.Plain({ img }) }, { class = "game-card" }))
    end
  end
  return {
    pandoc.Div(cards, { class = "card-gallery" }),
    pandoc.RawBlock("html", "<details class='card-table'><summary>Show as a table</summary>"),
    tbl,
    pandoc.RawBlock("html", "</details>"),
  }
end
