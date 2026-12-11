/* SPDX-FileCopyrightText: 2026 Noam Favier */
/* SPDX-License-Identifier: Apache-2.0 */

#include "libnf.h"
#include "printf.h"

static int nf_decimal_to_base(char res[], unsigned long n, char *base) {
  size_t i;
  size_t len;
  int tmp;
  int base_n;

  i = 0;
  tmp = 42;
  base_n = nf_strlen(base);
  while (n > 0) {
    res[i++] = base[n % base_n];
    n /= base_n;
  }
  len = i;
  i = (size_t)-1;
  while (++i < len / 2) {
    tmp = res[i];
    res[i] = res[len - i - 1];
    res[len - i - 1] = tmp;
  }
  return (len);
}

int pf_put_int(int n) {
  long nb;
  int sign;
  int ret;

  nb = n;
  sign = 0;
  if (nb < 0) {
    sign = write(1, "-", 1);
    nb = -nb;
  }
  ret = pf_put_base(nb, BASE_10);
  if (sign == -1 || ret == -1)
    return (-1);
  return (ret + sign);
}

int pf_put_str(char *str) {
  if (!str)
    return (write(1, "(null)", 6));
  return (write(1, str, nf_strlen(str)));
}

int pf_put_ptr(void *p) {
  int count;
  int len;

  if (!p)
    return (write(1, "(nil)", 5));
  count = write(1, "0x", 2);
  len = pf_put_base((unsigned long)p, BASE_16);
  if (len == -1 || count == -1)
    return (-1);
  return (len + count);
}

int pf_put_base(unsigned long n, char *base) {
  char buf[65];
  int len;

  if (n == 0)
    return (write(1, "0", 1));
  len = nf_decimal_to_base(buf, n, base);
  return (write(1, buf, len));
}
