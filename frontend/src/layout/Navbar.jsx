import { useLocation } from "react-router-dom";
import { Notification, SearchNormal1 } from "iconsax-react";

const pageTitles = {
  "/": "داشبورد",
  "/analyze": "تحلیل جدید",
  "/history": "تاریخچه جلسات",
  "/settings": "تنظیمات",
};

export default function Navbar() {
  const { pathname } = useLocation();

  const title = pathname.startsWith("/meetings/")
    ? "جزئیات جلسه"
    : pageTitles[pathname] || "Smart Meeting AI";

  return (
    <header className="flex h-20 items-center justify-between border-b border-base-300 bg-base-100/80 px-6 backdrop-blur-xl md:px-10">
      <div>
        <h2 className="text-lg font-black">{title}</h2>
        <p className="mt-1 text-xs text-base-content/50">
          سامانه هوشمند مدیریت و تحلیل جلسات
        </p>
      </div>

      <div className="flex items-center gap-3">
        <button className="btn btn-ghost btn-circle">
          <SearchNormal1 size={21} />
        </button>

        <button className="btn btn-ghost btn-circle">
          <Notification size={21} />
        </button>

        <div className="grid size-10 place-items-center rounded-xl bg-primary/10 font-black text-primary">
          T
        </div>
      </div>
    </header>
  );
}
