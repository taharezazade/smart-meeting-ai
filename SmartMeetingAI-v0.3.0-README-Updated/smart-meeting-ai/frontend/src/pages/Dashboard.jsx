import { useEffect, useState } from "react";
import { Link } from "react-router-dom";
import { Add, AudioSquare, Clock, DocumentText, Activity, Music } from "iconsax-react";
import toast from "react-hot-toast";
import { meetingApi } from "../services/api";

export default function Dashboard() {
  const [meetings, setMeetings] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    meetingApi.getAll().then(({ data }) => setMeetings(data)).catch(() => toast.error("دریافت اطلاعات داشبورد ناموفق بود.")).finally(() => setLoading(false));
  }, []);

  const stats = [
    { title: "تعداد جلسات", value: meetings.length, icon: DocumentText },
    { title: "جلسات در حال پردازش", value: meetings.filter((item) => ["queued", "processing"].includes(item.status)).length, icon: Activity },
    { title: "جلسات تحلیل‌شده", value: meetings.filter((item) => item.status === "completed").length, icon: AudioSquare },
    { title: "جلسات ناموفق", value: meetings.filter((item) => item.status === "failed").length, icon: Clock },
  ];

  return (
    <section className="mx-auto w-full max-w-7xl space-y-6 sm:space-y-8">
      <div className="glass-panel relative overflow-hidden p-5 sm:p-8 lg:p-12">
        <div className="relative z-10 max-w-2xl">
          <span className="text-xs font-bold text-primary sm:text-sm">هوش مصنوعی در خدمت جلسات شما</span>
          <h1 className="mt-4 text-2xl font-black leading-relaxed sm:text-3xl lg:text-4xl">به Smart Meeting AI خوش آمدید</h1>
          <p className="mt-4 text-sm leading-8 text-base-content/60 sm:text-base">فایل صوتی یا تصویری جلسات، کلاس‌ها و سمینارها را به متن تبدیل کنید و خلاصه، تصمیمات و اقدامات را استخراج کنید.</p>
          <Link to="/analyze" className="btn btn-primary mt-6 w-full rounded-xl sm:mt-7 sm:w-auto sm:px-6"><Add size={20} />شروع تحلیل جدید</Link>
        </div>
      </div>

      <div className="grid grid-cols-1 gap-3 min-[480px]:grid-cols-2 xl:grid-cols-4 sm:gap-4">
        {stats.map(({ title, value, icon: Icon }) => <div key={title} className="glass-panel flex min-w-0 items-center gap-3 p-4 sm:gap-4 sm:p-5"><div className="grid size-11 shrink-0 place-items-center rounded-2xl bg-primary/10 text-primary sm:size-12"><Icon size={24} /></div><div className="min-w-0"><p className="truncate text-xs text-base-content/55 sm:text-sm">{title}</p><p className="mt-1 text-xl font-black sm:text-2xl">{loading ? "—" : value.toLocaleString("fa-IR")}</p></div></div>)}
      </div>

      <div className="glass-panel p-5 sm:p-6">
        <div className="flex flex-wrap items-center justify-between gap-3"><h2 className="font-black">جلسات اخیر</h2><Link to="/history" className="text-xs font-bold text-primary sm:text-sm">مشاهده تاریخچه</Link></div>
        {loading ? <div className="grid py-10 place-items-center"><span className="loading loading-spinner loading-md text-primary" /></div> : meetings.length === 0 ? <div className="py-10 text-center text-sm text-base-content/50 sm:py-12">هنوز جلسه‌ای برای نمایش وجود ندارد.</div> : <div className="mt-4 space-y-3">{meetings.slice(0, 5).map((meeting) => <Link key={meeting.id} to={`/meetings/${meeting.id}`} className="flex items-center gap-3 rounded-xl bg-base-200/50 p-3 transition hover:bg-base-200"><Music size={21} className="shrink-0 text-primary" /><span className="min-w-0 flex-1 truncate text-sm font-semibold">{meeting.title}</span><span className="text-xs text-base-content/50">{new Date(meeting.created_at).toLocaleDateString("fa-IR")}</span></Link>)}</div>}
      </div>
    </section>
  );
}
