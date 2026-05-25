import { ButtonHTMLAttributes, CSSProperties, InputHTMLAttributes } from "react";

export function Button({
  className = "",
  variant = "primary",
  ...props
}: ButtonHTMLAttributes<HTMLButtonElement> & {
  variant?: "primary" | "secondary" | "ghost" | "danger" | "accent";
}) {
  const base =
    "inline-flex items-center justify-center rounded-xl px-4 py-2.5 text-sm font-semibold transition disabled:opacity-50";
  const variants = {
    primary:
      "bg-violet-600 text-white hover:bg-violet-500 shadow-lg shadow-violet-600/25",
    accent: "bg-fuchsia-600 text-white hover:bg-fuchsia-500",
    secondary: "bg-stone-800 text-stone-100 hover:bg-stone-700",
    ghost: "text-stone-400 hover:bg-stone-800/80 hover:text-white",
    danger: "bg-rose-600 text-white hover:bg-rose-500",
  };
  return (
    <button className={`${base} ${variants[variant]} ${className}`} {...props} />
  );
}

export function Input({
  className = "",
  ...props
}: InputHTMLAttributes<HTMLInputElement>) {
  return (
    <input
      className={`w-full rounded-xl border border-stone-700 bg-stone-900/90 px-3 py-2.5 text-sm text-white outline-none placeholder:text-stone-500 focus:border-violet-500/60 focus:ring-2 focus:ring-violet-500/20 ${className}`}
      {...props}
    />
  );
}

export function Label({ children }: { children: React.ReactNode }) {
  return (
    <label className="mb-1.5 block text-xs font-semibold uppercase tracking-wide text-stone-500">
      {children}
    </label>
  );
}

export function Card({
  children,
  className = "",
  style,
}: {
  children: React.ReactNode;
  className?: string;
  style?: CSSProperties;
}) {
  return (
    <div
      className={`rounded-2xl border border-stone-800/80 bg-stone-900/70 p-5 shadow-xl backdrop-blur-sm ${className}`}
      style={style}
    >
      {children}
    </div>
  );
}
