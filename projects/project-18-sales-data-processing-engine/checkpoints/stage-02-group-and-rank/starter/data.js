// data.js · fictional sales export (CSV text) for practice. Provided.
const SALES_CSV = "date,region,rep,product,units,unitPrice\n2026-07-03,North,Ana,Widget,10,4.5\n2026-07-11,South,Ben,Gadget,3,19.99\n2026-07-19,North,Cy,Widget,7,4.5\n2026-08-02,East,Ana,Gizmo,5,12\n2026-08-15,South,Ben,Widget,12,4.5\n2026-08-28,North,Cy,Gadget,2,19.99\n2026-09-04,East,Dee,Gizmo,8,12\n2026-09-21,North,Ana,Gadget,4,19.99";

if (typeof module !== "undefined" && module.exports) {
  module.exports = { SALES_CSV };
}
