/* SPDX-FileCopyrightText: 2026 Noam Favier */
/* SPDX-License-Identifier: Apache-2.0 */

#include "libnf.h"

void nf_striteri(char *s, void (*f)(unsigned int, char *)) {
  unsigned int i;

  i = (unsigned int)-1;
  while (s[++i])
    (*f)(i, &s[i]);
}
