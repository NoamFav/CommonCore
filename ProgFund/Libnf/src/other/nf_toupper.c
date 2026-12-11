/* SPDX-FileCopyrightText: 2026 Noam Favier */
/* SPDX-License-Identifier: Apache-2.0 */

#include "libnf.h"

int nf_toupper(int c) {
  if (c >= 'a' && c <= 'z')
    c -= 32;
  return (c);
}
