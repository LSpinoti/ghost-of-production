<?php // A made-up company: six customers, each on a recurring invoice. Uses the app's own factories and repositories.
require '/opt/patient/app/vendor/autoload.php'; $app = require '/opt/patient/app/bootstrap/app.php';
$app->make(Illuminate\Contracts\Console\Kernel::class)->bootstrap();
use App\Models\{Company,User,Client,ClientContact,RecurringInvoice}; use App\Factory\{RecurringInvoiceFactory,ClientFactory,ClientContactFactory,InvoiceItemFactory};
$c = Company::first(); $u = User::first();
$s = $c->settings; $s->name = 'Fezziwig Toys'; $s->email = 'billing@fezziwig.example'; $s->enable_reminder1 = true; $s->schedule_reminder1 = 'after_due_date'; $s->num_days_reminder1 = 7; $c->settings = $s; $c->save();
$people = [['Cratchit & Sons','bob@cratchit.example',5,120],['Marley Estates','jacob@marley.example',5,840],['Tiny Tim Toys','tim@tinytim.example',5,65],['Fred Holywell Ltd','fred@holywell.example',5,310],['Belle Interiors','belle@belle.example',7,450],['Old Joe Pawn','joe@oldjoe.example',9,1500]];
foreach ($people as [$n,$e,$f,$amt]) {
  $cl = ClientFactory::create($c->id,$u->id); $cl->name=$n; $cl->save(); $cl->number=$cl->getNextClientNumber($cl); $cl->save();
  $k = ClientContactFactory::create($c->id,$u->id); $k->client_id=$cl->id; $k->first_name=explode(' ',$n)[0]; $k->email=$e; $k->is_primary=true; $k->send_email=true; $k->save();
  $r = RecurringInvoiceFactory::create($c->id,$u->id); $r->client_id=$cl->id; $r->frequency_id=$f; $r->remaining_cycles=-1; $r->auto_bill='off'; $r->due_date_days='terms';
  $i = InvoiceItemFactory::create(); $i->quantity=1; $i->cost=$amt; $i->product_key='TOYS'; $i->notes='Toy subscription'; $r->line_items=[$i]; $r->next_send_date=now()->addDays(3)->format('Y-m-d'); $r->next_send_date_client=$r->next_send_date; $r->save();
  $r = $r->calc()->getRecurringInvoice(); $r->service()->createInvitations()->start()->save(); echo "$n next {$r->next_send_date} status {$r->status_id} amount {$r->amount}\n";
}
