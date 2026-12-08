import { Link } from "react-router-dom";
import { Add, AudioSquare, Clock, DocumentText, Activity } from "iconsax-react";

const stats = [
  {
    title: "تعداد جلسات",
    value: "۰",
    icon: DocumentText,
  },
  {
    title: "جلسات در حال پردازش",
    value: "۰",
    icon: Activity,
  },
  {
    title: "جلسات تحلیل‌شده",
    value: "۰",
    icon: AudioSquare,
  },
  {
    title: "تاریخچه",
    value: "۰",
    icon: Clock,
  },
];

export default function Dashboard() {
  return (
    <section className="space-y-8">
      <div className="glass-panel relative overflow-hidden p-8 md:p-12">
        <div className="relative z-10 max-w-2xl">
          <span className="text-sm font-bold text-primary">
            هوش مصنوعی در خدمت جلسات شما
          </span>

          <h1 className="mt-4 text-3xl font-black leading-relaxed md:text-4xl">
            به Smart Meeting AI خوش آمدید
          </h1>

          <p className="mt-4 text-sm leading-8 text-base-content/60">
            فایل صوتی یا تصویری جلسات، کلاس‌ها و سمینارها را تحلیل کنید. متن
            پیاده‌سازی‌شده، خلاصه مدیریتی، تصمیمات و وظایف قابل پیگیری را دریافت
            کنید.
          </p>

          <Link to="/analyze" className="btn btn-primary mt-7 rounded-xl px-6">
            <Add size={20} />
            شروع تحلیل جدید
          </Link>
        </div>
      </div>

      <div className="grid gap-4 sm:grid-cols-2 xl:grid-cols-4">
        {stats.map(({ title, value, icon: Icon }) => (
          <div key={title} className="glass-panel flex items-center gap-4 p-5">
            <div className="grid size-12 shrink-0 place-items-center rounded-2xl bg-primary/10 text-primary">
              <Icon size={25} />
            </div>

            <div>
              <p className="text-sm text-base-content/55">{title}</p>

              <p className="mt-1 text-2xl font-black">{value}</p>
            </div>
          </div>
        ))}
      </div>

      <div className="glass-panel p-6">
        <div className="flex items-center justify-between">
          <h2 className="font-black">جلسات اخیر</h2>

          <Link to="/history" className="text-sm font-bold text-primary">
            مشاهده تاریخچه
          </Link>
        </div>

        <div className="py-12 text-center text-sm text-base-content/50">
          هنوز جلسه‌ای برای نمایش وجود ندارد.
        </div>
      </div>
    </section>
  );
}
