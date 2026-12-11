/* SPDX-FileCopyrightText: 2026 Noam Favier */
/* SPDX-License-Identifier: Apache-2.0 */

#ifndef NF_PRINTF_H
#define NF_PRINTF_H

#include <stdarg.h>
#include <stddef.h>
#include <unistd.h>

#define BASE_10 "0123456789"
#define BASE_16 "0123456789abcdef"
#define BASE_16_UP "0123456789ABCDEF"

int nf_printf(const char *format, ...);
int pf_put_int(int n);
int pf_put_str(char *s);
int pf_put_base(unsigned long n, char *base);
int pf_put_ptr(void *p);

#endif
