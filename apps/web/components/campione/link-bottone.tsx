import type { ReactNode } from "react";
import Link from "next/link";
import { buttonVariants } from "@/components/ui/button";
import { cn } from "@/lib/utils";

export interface LinkBottoneProps {
  href: string;
  children: ReactNode;
  variante?: "default" | "outline";
  className?: string;
}

/**
 * Un link con l'aspetto di un pulsante. cn() serve a risolvere i conflitti
 * tra le classi di buttonVariants (per esempio border-transparent e border-input).
 */
export function LinkBottone({
  href,
  children,
  variante = "default",
  className,
}: LinkBottoneProps) {
  return (
    <Link href={href} className={cn(buttonVariants({ variant: variante }), "h-10 px-4", className)}>
      {children}
    </Link>
  );
}
