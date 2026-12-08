import { useRef, useState } from "react";
import { useNavigate } from "react-router-dom";

import toast from "react-hot-toast";

import {
  DocumentUpload,
  Music,
  CloseCircle,
  Play,
  DocumentText,
} from "iconsax-react";

import { meetingApi } from "../../services/api";

const ACCEPTED = ".mp3,.wav,.m4a,.ogg,.flac,.webm,.mp4";

const MAX_FILE_SIZE = 500 * 1024 * 1024;

export default function AudioUploader() {
  const inputRef = useRef(null);

  const navigate = useNavigate();

  const [file, setFile] = useState(null);

  const [language, setLanguage] = useState("auto");

  const [glossary, setGlossary] = useState("");

  const [dragging, setDragging] = useState(false);

  const [uploading, setUploading] = useState(false);

  const [progress, setProgress] = useState(0);

  function selectFile(nextFile) {
    if (!nextFile) return;

    const allowed = /\.(mp3|wav|m4a|ogg|flac|webm|mp4)$/i.test(nextFile.name);

    if (!allowed) {
      toast.error("فرمت فایل پشتیبانی نمی‌شود.");
      return;
    }

    if (nextFile.size > MAX_FILE_SIZE) {
      toast.error("حجم فایل نباید بیشتر از ۵۰۰ مگابایت باشد.");
      return;
    }

    setFile(nextFile);
    setProgress(0);

    if (inputRef.current) {
      inputRef.current.value = "";
    }

    toast.success("فایل انتخاب شد.");
  }

  function removeFile() {
    setFile(null);
    setProgress(0);

    if (inputRef.current) {
      inputRef.current.value = "";
    }
  }

  async function handleUpload() {
    if (!file) {
      toast.error("ابتدا یک فایل انتخاب کنید.");
      return;
    }

    const formData = new FormData();

    formData.append("file", file);
    formData.append("language", language);
    formData.append("glossary", glossary);

    try {
      setUploading(true);
      setProgress(0);

      const response = await meetingApi.upload(formData, (event) => {
        if (!event.total) return;

        const percentage = Math.round((event.loaded * 100) / event.total);

        setProgress(percentage);
      });

      toast.success("فایل با موفقیت دریافت شد.");

      const meetingId = response.data.meeting.id;

      navigate(`/meetings/${meetingId}`);
    } catch (error) {
      const message =
        error.response?.data?.detail || "ارتباط با سرور برقرار نشد.";

      toast.error(typeof message === "string" ? message : "خطا در ارسال فایل.");
    } finally {
      setUploading(false);
    }
  }

  return (
    <div className="space-y-6">
      {/* Upload Area */}

      <div
        className={`glass-panel upload-zone p-8 text-center transition-all duration-300 md:p-12 ${
          dragging ? "upload-zone-active" : ""
        }`}
        onDragOver={(event) => {
          event.preventDefault();
          setDragging(true);
        }}
        onDragLeave={() => setDragging(false)}
        onDrop={(event) => {
          event.preventDefault();

          setDragging(false);

          selectFile(event.dataTransfer.files?.[0]);
        }}
      >
        <input
          ref={inputRef}
          type="file"
          accept={ACCEPTED}
          className="hidden"
          onChange={(event) => selectFile(event.target.files?.[0])}
        />

        <div className="upload-orb mx-auto mb-6 grid size-20 place-items-center rounded-3xl">
          <DocumentUpload size={38} variant="Bulk" />
        </div>

        <h2 className="mb-2 text-xl font-bold">
          فایل صوتی یا ویدئویی را اینجا رها کنید
        </h2>

        <p className="mb-6 text-sm leading-7 text-base-content/60">
          یا از طریق دکمه زیر فایل موردنظر را انتخاب کنید.
          <br />
          MP3، WAV، M4A، OGG، FLAC، WEBM و MP4
        </p>

        <button
          type="button"
          className="btn btn-primary rounded-2xl px-7"
          disabled={uploading}
          onClick={() => inputRef.current?.click()}
        >
          انتخاب فایل
        </button>
      </div>

      {/* Selected File */}

      {file && (
        <div className="glass-panel p-5">
          <div className="flex items-center gap-4">
            <div className="grid size-12 shrink-0 place-items-center rounded-xl bg-primary/10 text-primary">
              <Music size={25} />
            </div>

            <div className="min-w-0 flex-1">
              <p className="truncate text-sm font-bold">{file.name}</p>

              <p className="mt-1 text-xs text-base-content/55">
                {(file.size / 1024 / 1024).toFixed(2)} MB
              </p>
            </div>

            <button
              type="button"
              className="btn btn-ghost btn-circle btn-sm"
              disabled={uploading}
              onClick={removeFile}
              aria-label="حذف فایل"
            >
              <CloseCircle size={21} />
            </button>
          </div>
        </div>
      )}

      {/* Analysis Settings */}

      <div className="glass-panel space-y-6 p-6">
        <div>
          <h3 className="mb-2 flex items-center gap-2 font-bold">
            <DocumentText size={21} className="text-primary" />
            تنظیمات تحلیل
          </h3>

          <p className="text-sm text-base-content/60">
            زبان محتوای فایل را مشخص کنید.
          </p>
        </div>

        {/* Language */}

        <div className="form-control">
          <label className="label">
            <span className="label-text font-semibold">زبان جلسه</span>
          </label>

          <select
            className="select select-bordered w-full rounded-xl"
            value={language}
            onChange={(event) => setLanguage(event.target.value)}
            disabled={uploading}
          >
            <option value="auto">تشخیص خودکار</option>

            <option value="fa">فارسی</option>

            <option value="en">انگلیسی</option>

            <option value="mixed">ترکیبی فارسی و انگلیسی</option>
          </select>
        </div>

        {/* Glossary */}

        <div className="form-control">
          <label className="label">
            <span className="label-text font-semibold">واژه‌نامه اختصاصی</span>

            <span className="label-text-alt">اختیاری</span>
          </label>

          <textarea
            className="textarea textarea-bordered min-h-28 w-full rounded-xl leading-7"
            placeholder="نام اشخاص، اصطلاحات تخصصی، کلمات انگلیسی و واژه‌های مهم را وارد کنید..."
            value={glossary}
            onChange={(event) => setGlossary(event.target.value)}
            disabled={uploading}
          />

          <label className="label">
            <span className="label-text-alt text-base-content/50">
              هر واژه یا اصطلاح را در یک خط وارد کنید.
            </span>
          </label>
        </div>

        {/* Upload Progress */}

        {uploading && (
          <div className="space-y-2">
            <div className="flex justify-between text-sm">
              <span>در حال ارسال فایل به سرور...</span>

              <span className="font-bold" dir="ltr">
                {progress}%
              </span>
            </div>

            <progress
              className="progress progress-primary w-full"
              value={progress}
              max="100"
            />
          </div>
        )}

        {/* Submit */}

        <button
          type="button"
          className="btn btn-primary w-full rounded-2xl"
          disabled={!file || uploading}
          onClick={handleUpload}
        >
          {uploading ? (
            <>
              <span className="loading loading-spinner loading-sm" />
              در حال ارسال فایل...
            </>
          ) : (
            <>
              <Play size={20} />
              شروع تحلیل
            </>
          )}
        </button>
      </div>
    </div>
  );
}
