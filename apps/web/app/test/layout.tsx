import type { ReactNode } from "react";
import { Testata } from "@/components/campione/testata";

export default function LayoutTest({ children }: Readonly<{ children: ReactNode }>) {
  return (
    <>
      <Testata />
      {children}
    </>
  );
}
