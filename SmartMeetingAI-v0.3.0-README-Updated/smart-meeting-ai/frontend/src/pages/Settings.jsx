import { useState } from "react";
import toast from "react-hot-toast";
import { Activity, Save2, Wifi } from "iconsax-react";
import { getApiBaseUrl, meetingApi, setApiBaseUrl } from "../services/api";

export default function Settings() {
  const [serverUrl, setServerUrl] = useState(getApiBaseUrl());
  const [checking, setChecking] = useState(false);
  const [serverState, setServerState] = useState(null);

  function saveSettings() {
    try {
      const saved = setApiBaseUrl(serverUrl);
      setServerUrl(saved);
      setServerState(null);
      toast.success("آدرس سرور ذخیره شد.");
    } catch (error) {
      toast.error(error.message);
    }
  }

  async function checkConnection() {
    setChecking(true);
    setServerState(null);
    try {
      const { data } = await meetingApi.health();
      setServerState({ ok: true, message: data.service || "API is online" });
      toast.success("ارتباط با سرور برقرار است.");
    } catch {
      setServerState({ ok: false, message: "سرور در دسترس نیست یا آدرس اشتباه است." });
      toast.error("اتصال به سرور برقرار نشد.");
    } finally {
      setChecking(false);
    }
  }

  return (
    <section className="mx-auto max-w-4xl space-y-6" dir="rtl">
      <header>
        <p className="mb-2 text-sm font-bold text-primary">پیکربندی برنامه</p>
        <h1 className="text-3xl font-black">تنظیمات</h1>
        <p className="mt-3 text-sm leading-7 text-base-content/60">آدرس سرور پردازش صوت را تنظیم کنید. در نسخه موبایل، این آدرس معمولاً IP رایانه‌ای است که Backend روی آن اجرا می‌شود.</p>
      </header>

      <div className="glass-panel space-y-5 p-6">
        <div className="flex items-center gap-3">
          <div className="grid size-11 place-items-center rounded-xl bg-primary/10 text-primary"><Wifi size={23} /></div>
          <div><h2 className="font-bold">اتصال به Backend</h2><p className="text-xs text-base-content/55">FastAPI · REST</p></div>
        </div>
        <label className="form-control gap-2">
          <span className="text-sm font-semibold">آدرس پایه API</span>
          <input className="input input-bordered w-full" dir="ltr" value={serverUrl} onChange={(event) => setServerUrl(event.target.value)} placeholder="http://192.168.1.10:8000" />
        </label>
        <div className="flex flex-wrap gap-2">
          <button className="btn btn-primary" onClick={saveSettings}><Save2 size={18} />ذخیره تنظیمات</button>
          <button className="btn btn-outline" onClick={checkConnection} disabled={checking}><Activity size={18} />{checking ? "در حال بررسی..." : "بررسی اتصال"}</button>
        </div>
        {serverState && <div className={`alert ${serverState.ok ? "alert-success" : "alert-error"}`} role="status">{serverState.message}</div>}
      </div>

      <div className="glass-panel space-y-2 p-6 text-sm leading-7 text-base-content/65">
        <h2 className="font-bold text-base-content">نکته نسخه موبایل</h2>
        <p>در نسخه فعلی Android، برنامه نقش Client را دارد و پردازش Whisper روی Backend اجرا می‌شود. گوشی و رایانه باید به یک شبکه دسترسی داشته باشند یا سرور از طریق HTTPS قابل دسترسی باشد. آدرس localhost در گوشی به خود گوشی اشاره می‌کند، نه رایانه.</p>
      </div>
    </section>
  );
}
